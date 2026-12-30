const $ = (id) => document.getElementById(id);

function escapeHtml(value) {
    return String(value ?? "").replace(/[&<>"']/g, (character) => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
    })[character]);
}

function classify(item) {
    if (!item.reachable) return "unreachable";
    if (!item.healthy) return "degraded";
    return "healthy";
}

function formatTime(value) {
    if (!value) return "—";

    const date = new Date(value);
    return Number.isNaN(date.getTime())
        ? "—"
        : date.toLocaleTimeString([], {
            hour: "2-digit",
            minute: "2-digit",
            second: "2-digit"
        });
}

function formatLatency(value) {
    return value == null ? "—" : `${Number(value).toFixed(2)} ms`;
}

function renderSummary(summary) {
    $("totalTargets").textContent = summary.monitored_targets;
    $("healthyTargets").textContent = summary.healthy;
    $("unhealthyTargets").textContent = summary.unhealthy;
    $("unreachableTargets").textContent = summary.unreachable;
    $("observationTotal").textContent =
        `${summary.total_observations.toLocaleString()} historical observations`;
}

function renderTargets(targets) {
    $("targetCount").textContent = `${targets.length} targets`;

    if (!targets.length) {
        $("targetsBody").innerHTML =
            '<tr><td colspan="5" class="empty">No targets found.</td></tr>';
        return;
    }

    $("targetsBody").innerHTML = targets.map((item) => {
        const state = classify(item);
        const label = {
            healthy: "Healthy",
            degraded: "Degraded",
            unreachable: "Unreachable"
        }[state];

        const latency = item.latency_ms;
        const barWidth = latency == null
            ? 0
            : Math.min(100, Math.max(3, Number(latency) / 2));

        return `
            <tr>
                <td>
                    <div class="target-name">${escapeHtml(item.target)}</div>
                    <div class="target-detail">
                        ${item.status_code ? `HTTP ${item.status_code}` : escapeHtml(item.error || "Latest check")}
                    </div>
                </td>
                <td><span class="protocol">${escapeHtml(item.protocol)}</span></td>
                <td><span class="status ${state}">${label}</span></td>
                <td>
                    <span class="latency-value">${formatLatency(latency)}</span>
                    <span class="latency-track">
                        <span class="latency-fill" style="display:block;width:${barWidth}%"></span>
                    </span>
                </td>
                <td class="timestamp">${formatTime(item.checked_at)}</td>
            </tr>
        `;
    }).join("");
}

function renderHistory(data) {
    $("observationCount").textContent = `${data.count} records`;

    if (!data.items.length) {
        $("historyBody").innerHTML =
            '<tr><td colspan="5" class="empty">No observations recorded yet.</td></tr>';
        return;
    }

    $("historyBody").innerHTML = data.items.map((item) => {
        const state = classify(item);
        const label = {
            healthy: "Healthy",
            degraded: "Degraded",
            unreachable: "Unreachable"
        }[state];

        return `
            <tr>
                <td class="timestamp">${formatTime(item.checked_at)}</td>
                <td class="target-name">${escapeHtml(item.target)}</td>
                <td><span class="protocol">${escapeHtml(item.protocol)}</span></td>
                <td><span class="status ${state}">${label}</span></td>
                <td>${formatLatency(item.latency_ms)}</td>
            </tr>
        `;
    }).join("");
}

async function refreshDashboard() {
    const button = $("refreshButton");
    button.disabled = true;

    try {
        const [summaryResponse, targetsResponse, historyResponse] =
            await Promise.all([
                fetch("/api/summary"),
                fetch("/api/targets"),
                fetch("/api/observations?limit=10")
            ]);

        if (!summaryResponse.ok || !targetsResponse.ok || !historyResponse.ok) {
            throw new Error("One or more API requests failed.");
        }

        const [summary, targets, history] = await Promise.all([
            summaryResponse.json(),
            targetsResponse.json(),
            historyResponse.json()
        ]);

        renderSummary(summary);
        renderTargets(targets);
        renderHistory(history);

        $("connectionPill").className = "connection-pill";
        $("connectionPill").innerHTML =
            '<span class="status-dot"></span> API connected';

        $("lastUpdated").textContent =
            `Updated ${new Date().toLocaleTimeString()}`;

    } catch (error) {
        $("connectionPill").className = "connection-pill offline";
        $("connectionPill").innerHTML =
            '<span class="status-dot"></span> API unavailable';

        $("lastUpdated").textContent = error.message;
    } finally {
        button.disabled = false;
    }
}

$("refreshButton").addEventListener("click", refreshDashboard);

refreshDashboard();
setInterval(refreshDashboard, 10000);
