
"use strict";

/**
 * ============================================================
 * BGIE™ HEALTHCARE AI STUDIO
 * Dashboard JavaScript
 * Neon-Persisted Chat Console
 * Conversation Archive
 * Active Sidebar Navigation
 * ============================================================
 */


// ============================================================
// DOM ELEMENTS
// ============================================================

const backendStatus = document.getElementById("backendStatus");
const backendDot = document.getElementById("backendDot");

const backendDescription = document.getElementById(
    "backendDescription"
);

const chatMessage = document.getElementById("chatMessage");

const sendRequestBtn = document.getElementById("sendRequestBtn");
const clearConsoleBtn = document.getElementById("clearConsoleBtn");

const responseArea = document.getElementById("responseArea");
const responseOutput = document.getElementById("responseOutput");
const responseStatus = document.getElementById("responseStatus");

const mobileMenuBtn = document.getElementById("mobileMenuBtn");
const sidebar = document.getElementById("sidebar");

const breadcrumbText = document.getElementById("breadcrumbText");
const topbarTitle = document.getElementById("topbarTitle");


// ============================================================
// ARCHIVE DOM ELEMENTS
// ============================================================

const archiveTotal = document.getElementById("archiveTotal");
const archivePageInfo = document.getElementById("archivePageInfo");

const archiveStartDate = document.getElementById("archiveStartDate");
const archiveEndDate = document.getElementById("archiveEndDate");
const archiveSource = document.getElementById("archiveSource");

const archiveFilterBtn = document.getElementById("archiveFilterBtn");
const archiveResetBtn = document.getElementById("archiveResetBtn");
const archiveExportBtn = document.getElementById("archiveExportBtn");

const archiveStatus = document.getElementById("archiveStatus");
const archiveTableBody = document.getElementById("archiveTableBody");

const archivePaginationSummary = document.getElementById(
    "archivePaginationSummary"
);

const archivePrevBtn = document.getElementById("archivePrevBtn");
const archiveNextBtn = document.getElementById("archiveNextBtn");


// ============================================================
// SIDEBAR NAVIGATION ELEMENTS
// ============================================================

const sectionNavigationLinks = document.querySelectorAll(
    "[data-section-nav]"
);

const navigationSections = Array.from(
    document.querySelectorAll(
        "#overview, #api-console, #conversation-archive, #about"
    )
);


// ============================================================
// PERSISTENT STORAGE CONFIGURATION
// ============================================================

const STORAGE_KEY = "bgie_healthcare_ai_dashboard_chat_v1";

const MAX_TRANSCRIPT_EXCHANGES = 100;


// ============================================================
// ARCHIVE CONFIGURATION
// ============================================================

const ARCHIVE_PAGE_SIZE = 20;

let archiveCurrentPage = 0;

let archiveTotalRecords = 0;

let archiveIsLoading = false;

let archiveCurrentRecords = [];


// ============================================================
// CONVERSATION STATE
// ============================================================

let conversationHistory = [];

let conversationTranscript = [];

let conversationSessionId = createSessionId();


// ============================================================
// NAVIGATION CONFIGURATION
// ============================================================

const navigationLabels = {
    overview: "Overview",
    "api-console": "API Console",
    "conversation-archive": "Conversation Archive",
    about: "About"
};

let navigationScrollScheduled = false;


// ============================================================
// GENERATE CONVERSATION SESSION ID
// ============================================================

function createSessionId() {

    if (
        window.crypto &&
        typeof window.crypto.randomUUID === "function"
    ) {
        return window.crypto.randomUUID();
    }

    return (
        "bgie-" +
        Date.now().toString(36) +
        "-" +
        Math.random().toString(36).substring(2, 15)
    );
}


// ============================================================
// SAVE CONVERSATION TO BROWSER STORAGE
// ============================================================

function saveConversation() {

    try {

        const conversationData = {
            sessionId: conversationSessionId,
            history: conversationHistory,
            transcript: conversationTranscript,
            updatedAt: new Date().toISOString()
        };

        localStorage.setItem(
            STORAGE_KEY,
            JSON.stringify(conversationData)
        );

    } catch (error) {

        console.error(
            "BGIE conversation storage error:",
            error
        );

    }
}


// ============================================================
// RESTORE CONVERSATION FROM BROWSER STORAGE
// ============================================================

function restoreConversation() {

    try {

        const savedData = localStorage.getItem(STORAGE_KEY);

        if (!savedData) {
            return;
        }

        const conversationData = JSON.parse(savedData);

        if (
            !conversationData ||
            !Array.isArray(conversationData.history) ||
            !Array.isArray(conversationData.transcript)
        ) {
            throw new Error("Invalid saved conversation format.");
        }

        conversationSessionId =
            typeof conversationData.sessionId === "string" &&
            conversationData.sessionId.trim()
                ? conversationData.sessionId
                : createSessionId();

        conversationHistory = conversationData.history
            .filter(message =>
                message &&
                ["user", "assistant"].includes(message.role) &&
                typeof message.content === "string"
            )
            .slice(-30);

        conversationTranscript = conversationData.transcript
            .filter(entry =>
                entry &&
                typeof entry.question === "string" &&
                typeof entry.answer === "string"
            )
            .slice(-MAX_TRANSCRIPT_EXCHANGES);

        saveConversation();

        renderConversation();

        if (responseStatus && conversationTranscript.length > 0) {

            responseStatus.textContent =
                `Restored Conversation · ${conversationTranscript.length} exchange(s)`;

            responseStatus.style.color = "#16a34a";

        }

    } catch (error) {

        console.error(
            "BGIE conversation restoration error:",
            error
        );

        conversationHistory = [];
        conversationTranscript = [];
        conversationSessionId = createSessionId();

        try {
            localStorage.removeItem(STORAGE_KEY);
        } catch (storageError) {
            console.error(storageError);
        }

    }
}


// ============================================================
// BACKEND HEALTH MONITOR
// ============================================================

async function checkBackendHealth() {

    if (!backendStatus) {
        return;
    }

    try {

        const response = await fetch("/health", {
            method: "GET",
            headers: {
                "Accept": "application/json"
            },
            cache: "no-store"
        });

        if (!response.ok) {
            throw new Error("Health check failed.");
        }

        const data = await response.json();

        backendStatus.textContent = "Operational";
        backendStatus.style.color = "#16a34a";

        if (backendDot) {
            backendDot.style.background = "#16a34a";
        }

        if (backendDescription) {
            backendDescription.textContent =
                `API version ${data.version} · Healthy`;
        }

    } catch (error) {

        backendStatus.textContent = "Unavailable";
        backendStatus.style.color = "#dc2626";

        if (backendDot) {
            backendDot.style.background = "#dc2626";
        }

        if (backendDescription) {
            backendDescription.textContent =
                "Unable to reach health endpoint.";
        }

        console.error("BGIE backend health error:", error);
    }
}


// ============================================================
// DISPLAY CONVERSATION TRANSCRIPT
// ============================================================

function renderConversation() {

    if (!responseArea || !responseOutput) {
        return;
    }

    responseArea.classList.remove("d-none");

    if (conversationTranscript.length === 0) {

        responseOutput.textContent =
            "Your conversation will appear here.";

        return;
    }

    const transcript = conversationTranscript.map(
        (entry, index) => {

            return [
                `MESSAGE ${index + 1}`,
                "==================================================",
                `YOU:\n${entry.question}`,
                "",
                "BGIE AI:",
                entry.answer,
                "",
                entry.status
                    ? `API STATUS: ${entry.status}`
                    : "",
                entry.interactionId
                    ? `NEON RECORD ID: ${entry.interactionId}`
                    : ""
            ].filter(Boolean).join("\n");

        }
    );

    responseOutput.textContent = transcript.join(
        "\n\n--------------------------------------------------\n\n"
    );
}


// ============================================================
// SEND CHAT REQUEST
// ============================================================

async function sendChatRequest() {

    if (!chatMessage || !sendRequestBtn) {
        return;
    }

    const message = chatMessage.value.trim();

    if (!message) {
        chatMessage.focus();
        return;
    }

    sendRequestBtn.disabled = true;

    sendRequestBtn.innerHTML = `
        <span class="spinner-border spinner-border-sm me-2"
              role="status"
              aria-hidden="true"></span>
        Processing...
    `;

    if (responseArea) {
        responseArea.classList.remove("d-none");
    }

    if (responseStatus) {
        responseStatus.textContent = "Sending request...";
        responseStatus.style.color = "#64748b";
    }

    const previousHistory = [...conversationHistory];

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json",
                "Accept": "application/json"
            },

            body: JSON.stringify({
                message: message,
                history: previousHistory,
                session_id: conversationSessionId,
                source: "FastAPI Dashboard"
            })

        });

        const data = await response.json();

        if (!response.ok) {

            const errorMessage =
                data.detail ||
                "The AI service could not process your request.";

            conversationTranscript.push({
                question: message,
                answer: `Request failed: ${errorMessage}`,
                status: response.status
            });

            conversationTranscript =
                conversationTranscript.slice(
                    -MAX_TRANSCRIPT_EXCHANGES
                );

            saveConversation();

            renderConversation();

            if (responseStatus) {
                responseStatus.textContent =
                    `${response.status} Error`;

                responseStatus.style.color = "#dc2626";
            }

            return;
        }

        if (
            !data.answer ||
            typeof data.answer !== "string" ||
            !data.session_id ||
            !data.interaction_id
        ) {
            throw new Error(
                "The AI backend returned an incomplete response."
            );
        }

        conversationSessionId = data.session_id;

        conversationHistory.push(
            {
                role: "user",
                content: message
            },
            {
                role: "assistant",
                content: data.answer
            }
        );

        conversationHistory = conversationHistory.slice(-30);

        conversationTranscript.push({
            question: message,
            answer: data.answer,
            status: response.status,
            interactionId: data.interaction_id
        });

        conversationTranscript =
            conversationTranscript.slice(
                -MAX_TRANSCRIPT_EXCHANGES
            );

        saveConversation();

        renderConversation();

        if (responseStatus) {
            responseStatus.textContent =
                `Saved to Neon · Record #${data.interaction_id} · ${conversationTranscript.length} exchange(s)`;

            responseStatus.style.color = "#16a34a";
        }

        chatMessage.value = "";

    } catch (error) {

        conversationTranscript.push({
            question: message,
            answer: `Unable to process request: ${error.message}`,
            status: "Connection Error"
        });

        conversationTranscript =
            conversationTranscript.slice(
                -MAX_TRANSCRIPT_EXCHANGES
            );

        saveConversation();

        renderConversation();

        if (responseStatus) {
            responseStatus.textContent = "Connection Error";
            responseStatus.style.color = "#dc2626";
        }

        console.error("BGIE API request error:", error);

    } finally {

        sendRequestBtn.disabled = false;

        sendRequestBtn.innerHTML = `
            <i class="bi bi-send me-2"></i>
            Send Request
        `;

        if (chatMessage) {
            chatMessage.focus();
        }

        // Refresh the archive to show newly persisted records.
        loadConversationArchive();
    }
}


// ============================================================
// CLEAR CURRENT CONVERSATION
// ============================================================

function clearConsole() {

    // Clear only the current browser conversation.
    // This does NOT delete records from Neon.

    conversationHistory = [];

    conversationTranscript = [];

    conversationSessionId = createSessionId();

    try {

        localStorage.removeItem(STORAGE_KEY);

    } catch (error) {

        console.error(
            "BGIE conversation clearing error:",
            error
        );

    }

    if (chatMessage) {
        chatMessage.value = "";
    }

    if (responseArea) {
        responseArea.classList.add("d-none");
    }

    if (responseOutput) {
        responseOutput.textContent = "";
    }

    if (responseStatus) {
        responseStatus.textContent = "Waiting";
    }

    if (chatMessage) {
        chatMessage.focus();
    }
}


// ============================================================
// ARCHIVE: BUILD API QUERY PARAMETERS
// ============================================================

function getArchiveQueryParameters() {

    const parameters = new URLSearchParams();

    parameters.set("limit", String(ARCHIVE_PAGE_SIZE));

    parameters.set(
        "offset",
        String(archiveCurrentPage * ARCHIVE_PAGE_SIZE)
    );

    if (archiveStartDate && archiveStartDate.value) {
        parameters.set("start_date", archiveStartDate.value);
    }

    if (archiveEndDate && archiveEndDate.value) {
        parameters.set("end_date", archiveEndDate.value);
    }

    if (archiveSource && archiveSource.value) {
        parameters.set("source", archiveSource.value);
    }

    return parameters;
}


// ============================================================
// ARCHIVE: STATUS MESSAGE
// ============================================================

function setArchiveStatus(message, isError = false) {

    if (!archiveStatus) {
        return;
    }

    archiveStatus.textContent = message;

    archiveStatus.style.color = isError
        ? "#dc2626"
        : "#64748b";
}


// ============================================================
// ARCHIVE: EMPTY TABLE ROW
// ============================================================

function showArchiveMessage(message, colspan = 8) {

    if (!archiveTableBody) {
        return;
    }

    const row = document.createElement("tr");
    const cell = document.createElement("td");

    cell.colSpan = colspan;
    cell.className = "text-center py-4 text-muted";
    cell.textContent = message;

    row.appendChild(cell);

    archiveTableBody.replaceChildren(row);
}


// ============================================================
// ARCHIVE: FORMAT DATE
// ============================================================

function formatArchiveDate(value) {

    if (!value) {
        return "—";
    }

    const date = new Date(value);

    if (Number.isNaN(date.getTime())) {
        return String(value);
    }

    return new Intl.DateTimeFormat("en-NG", {
        dateStyle: "medium",
        timeStyle: "short",
        timeZone: "Africa/Lagos"
    }).format(date);
}


// ============================================================
// ARCHIVE: CREATE SAFE TABLE CELL
// ============================================================

function createArchiveCell(value, className = "") {

    const cell = document.createElement("td");

    cell.textContent =
        value === null || value === undefined || value === ""
            ? "—"
            : String(value);

    if (className) {
        cell.className = className;
    }

    return cell;
}


// ============================================================
// ARCHIVE: RENDER RECORDS
// ============================================================

function renderArchiveRecords(records) {

    if (!archiveTableBody) {
        return;
    }

    if (!Array.isArray(records) || records.length === 0) {

        showArchiveMessage(
            "No conversation records found for the selected filters."
        );

        return;
    }

    const fragment = document.createDocumentFragment();

    records.forEach(record => {

        const row = document.createElement("tr");

        const statusCell = document.createElement("td");

        const statusBadge = document.createElement("span");

        const normalizedStatus = String(
            record.status || "unknown"
        ).toLowerCase();

        statusBadge.className =
            normalizedStatus === "success"
                ? "badge bg-success-subtle text-success"
                : "badge bg-danger-subtle text-danger";

        statusBadge.textContent =
            normalizedStatus.toUpperCase();

        statusCell.appendChild(statusBadge);

        row.appendChild(
            createArchiveCell(record.id, "text-nowrap")
        );

        row.appendChild(
            createArchiveCell(
                formatArchiveDate(record.created_at),
                "text-nowrap"
            )
        );

        row.appendChild(
            createArchiveCell(record.source)
        );

        row.appendChild(
            createArchiveCell(record.session_id)
        );

        row.appendChild(
            createArchiveCell(record.question)
        );

        row.appendChild(
            createArchiveCell(record.answer)
        );

        row.appendChild(
            createArchiveCell(record.model)
        );

        row.appendChild(statusCell);

        fragment.appendChild(row);

    });

    archiveTableBody.replaceChildren(fragment);
}


// ============================================================
// ARCHIVE: UPDATE PAGINATION
// ============================================================

function updateArchivePagination() {

    const totalPages = Math.ceil(
        archiveTotalRecords / ARCHIVE_PAGE_SIZE
    );

    const currentPageDisplay = archiveTotalRecords === 0
        ? 0
        : archiveCurrentPage + 1;

    if (archivePageInfo) {

        archivePageInfo.textContent =
            `Page ${currentPageDisplay} of ${totalPages}`;

    }

    if (archivePaginationSummary) {

        const startRecord = archiveTotalRecords === 0
            ? 0
            : archiveCurrentPage * ARCHIVE_PAGE_SIZE + 1;

        const endRecord = Math.min(
            (archiveCurrentPage + 1) * ARCHIVE_PAGE_SIZE,
            archiveTotalRecords
        );

        archivePaginationSummary.textContent =
            `Showing ${startRecord}–${endRecord} of ${archiveTotalRecords} records`;

    }

    if (archivePrevBtn) {

        archivePrevBtn.disabled =
            archiveIsLoading ||
            archiveCurrentPage <= 0;

    }

    if (archiveNextBtn) {

        archiveNextBtn.disabled =
            archiveIsLoading ||
            archiveCurrentPage >= totalPages - 1;

    }
}


// ============================================================
// ARCHIVE: LOAD CONVERSATION RECORDS
// ============================================================

async function loadConversationArchive() {

    if (!archiveTableBody || archiveIsLoading) {
        return;
    }

    archiveIsLoading = true;

    updateArchivePagination();

    setArchiveStatus("Loading conversation archive...");

    showArchiveMessage("Loading records...");

    try {

        const parameters = getArchiveQueryParameters();

        const response = await fetch(
            `/api/interactions?${parameters.toString()}`,
            {
                method: "GET",
                headers: {
                    "Accept": "application/json"
                },
                cache: "no-store"
            }
        );

        const data = await response.json();

        if (!response.ok) {

            throw new Error(
                data.detail ||
                "Unable to retrieve conversation archive."
            );

        }

        if (
            !Array.isArray(data.records) ||
            typeof data.total !== "number"
        ) {
            throw new Error(
                "The archive endpoint returned an invalid response."
            );
        }

        archiveCurrentRecords = data.records;

        archiveTotalRecords = data.total;

        if (archiveTotal) {
            archiveTotal.textContent =
                archiveTotalRecords.toLocaleString("en-NG");
        }

        renderArchiveRecords(archiveCurrentRecords);

        setArchiveStatus(
            `Archive updated successfully · ${archiveTotalRecords.toLocaleString("en-NG")} record(s)`
        );

    } catch (error) {

        archiveCurrentRecords = [];

        archiveTotalRecords = 0;

        if (archiveTotal) {
            archiveTotal.textContent = "0";
        }

        showArchiveMessage(
            "Unable to load conversation archive."
        );

        setArchiveStatus(
            error.message || "Archive loading failed.",
            true
        );

        console.error(
            "BGIE conversation archive error:",
            error
        );

    } finally {

        archiveIsLoading = false;

        updateArchivePagination();

    }
}


// ============================================================
// ARCHIVE: APPLY FILTERS
// ============================================================

function filterConversationArchive() {

    const startDate = archiveStartDate
        ? archiveStartDate.value
        : "";

    const endDate = archiveEndDate
        ? archiveEndDate.value
        : "";

    if (
        startDate &&
        endDate &&
        startDate > endDate
    ) {

        setArchiveStatus(
            "Start date cannot be later than end date.",
            true
        );

        if (archiveStartDate) {
            archiveStartDate.focus();
        }

        return;
    }

    archiveCurrentPage = 0;

    loadConversationArchive();
}


// ============================================================
// ARCHIVE: RESET FILTERS
// ============================================================

function resetConversationArchiveFilters() {

    if (archiveStartDate) {
        archiveStartDate.value = "";
    }

    if (archiveEndDate) {
        archiveEndDate.value = "";
    }

    if (archiveSource) {
        archiveSource.value = "";
    }

    archiveCurrentPage = 0;

    loadConversationArchive();
}


// ============================================================
// ARCHIVE: PAGINATION
// ============================================================

function goToPreviousArchivePage() {

    if (
        archiveIsLoading ||
        archiveCurrentPage <= 0
    ) {
        return;
    }

    archiveCurrentPage -= 1;

    loadConversationArchive();
}


function goToNextArchivePage() {

    const totalPages = Math.ceil(
        archiveTotalRecords / ARCHIVE_PAGE_SIZE
    );

    if (
        archiveIsLoading ||
        archiveCurrentPage >= totalPages - 1
    ) {
        return;
    }

    archiveCurrentPage += 1;

    loadConversationArchive();
}


// ============================================================
// ARCHIVE: EXPORT EXCEL WORKBOOK
// ============================================================

async function exportConversationArchive() {

    if (!archiveExportBtn) {
        return;
    }

    const originalButtonContent =
        archiveExportBtn.innerHTML;

    archiveExportBtn.disabled = true;

    archiveExportBtn.innerHTML = `
        <span class="spinner-border spinner-border-sm me-2"
              role="status"
              aria-hidden="true"></span>
        Preparing Excel...
    `;

    setArchiveStatus("Preparing Excel export...");

    try {

        const parameters = getArchiveQueryParameters();

        // Export all matching records, not just the current page.
        parameters.delete("limit");
        parameters.delete("offset");

        const response = await fetch(
            `/api/interactions/export?${parameters.toString()}`,
            {
                method: "GET",
                cache: "no-store"
            }
        );

        if (!response.ok) {

            let errorMessage =
                "Unable to export conversation archive.";

            try {

                const data = await response.json();

                errorMessage =
                    data.detail || errorMessage;

            } catch (parseError) {

                console.error(
                    "BGIE export error response:",
                    parseError
                );

            }

            throw new Error(errorMessage);
        }

        const blob = await response.blob();

        if (blob.size === 0) {
            throw new Error("The exported workbook is empty.");
        }

        const disposition =
            response.headers.get("Content-Disposition") || "";

        const filenameMatch =
            disposition.match(/filename="?([^"]+)"?/i);

        const filename = filenameMatch
            ? filenameMatch[1]
            : "bgie_conversation_archive.xlsx";

        const downloadUrl = URL.createObjectURL(blob);

        const downloadLink = document.createElement("a");

        downloadLink.href = downloadUrl;
        downloadLink.download = filename;

        document.body.appendChild(downloadLink);

        downloadLink.click();

        downloadLink.remove();

        URL.revokeObjectURL(downloadUrl);

        setArchiveStatus(
            `Excel workbook exported successfully · ${filename}`
        );

    } catch (error) {

        setArchiveStatus(
            error.message || "Excel export failed.",
            true
        );

        console.error(
            "BGIE Excel export error:",
            error
        );

    } finally {

        archiveExportBtn.disabled = false;

        archiveExportBtn.innerHTML =
            originalButtonContent;

    }
}


// ============================================================
// SIDEBAR NAVIGATION: SET ACTIVE SECTION
// ============================================================

function setActiveNavigation(sectionId) {

    if (!navigationLabels[sectionId]) {
        return;
    }

    sectionNavigationLinks.forEach(link => {

        const isActive =
            link.dataset.targetSection === sectionId;

        link.classList.toggle("active", isActive);

        if (isActive) {
            link.setAttribute("aria-current", "location");
        } else {
            link.removeAttribute("aria-current");
        }

    });

    const sectionLabel = navigationLabels[sectionId];

    if (breadcrumbText) {
        breadcrumbText.textContent = sectionLabel;
    }

    if (topbarTitle) {
        topbarTitle.textContent = sectionLabel;
    }

}


// ============================================================
// SIDEBAR NAVIGATION: MOBILE MENU
// ============================================================

function toggleSidebar() {

    if (!sidebar) {
        return;
    }

    const isOpen = sidebar.classList.toggle("open");

    if (mobileMenuBtn) {
        mobileMenuBtn.setAttribute(
            "aria-expanded",
            String(isOpen)
        );
    }

}


// ============================================================
// SIDEBAR NAVIGATION: CLOSE MOBILE MENU
// ============================================================

function closeMobileSidebar() {

    if (
        window.innerWidth <= 900 &&
        sidebar
    ) {

        sidebar.classList.remove("open");

        if (mobileMenuBtn) {
            mobileMenuBtn.setAttribute(
                "aria-expanded",
                "false"
            );
        }

    }

}


// ============================================================
// SIDEBAR NAVIGATION: LINK EVENTS
// ============================================================

sectionNavigationLinks.forEach(link => {

    link.addEventListener("click", () => {

        const sectionId = link.dataset.targetSection;

        setActiveNavigation(sectionId);

        closeMobileSidebar();

    });

});


// ============================================================
// SIDEBAR NAVIGATION: SCROLL POSITION TRACKING
// ============================================================

function updateActiveNavigationOnScroll() {

    if (navigationSections.length === 0) {
        return;
    }

    const activationPoint = window.innerHeight * 0.35;

    let activeSection = navigationSections[0];

    navigationSections.forEach(section => {

        const sectionPosition =
            section.getBoundingClientRect();

        if (sectionPosition.top <= activationPoint) {
            activeSection = section;
        }

    });

    // Ensure the final section becomes active at the bottom.
    const reachedPageBottom =
        window.innerHeight + window.scrollY >=
        document.documentElement.scrollHeight - 5;

    if (reachedPageBottom) {

        activeSection = navigationSections[
            navigationSections.length - 1
        ];

    }

    setActiveNavigation(activeSection.id);

}


// ============================================================
// SIDEBAR NAVIGATION: SCROLL EVENT HANDLER
// ============================================================

function handleNavigationScroll() {

    if (navigationScrollScheduled) {
        return;
    }

    navigationScrollScheduled = true;

    window.requestAnimationFrame(() => {

        updateActiveNavigationOnScroll();

        navigationScrollScheduled = false;

    });

}


// ============================================================
// SIDEBAR NAVIGATION: INITIALIZE SCROLL TRACKING
// ============================================================

function initializeSectionObserver() {

    if (navigationSections.length === 0) {
        return;
    }

    window.addEventListener(
        "scroll",
        handleNavigationScroll,
        { passive: true }
    );

    window.addEventListener(
        "resize",
        handleNavigationScroll
    );

    updateActiveNavigationOnScroll();

}


// ============================================================
// SIDEBAR NAVIGATION: INITIALIZE
// ============================================================

function initializeSidebarNavigation() {

    const initialSection =
        window.location.hash.replace("#", "");

    const validSection = navigationLabels[initialSection]
        ? initialSection
        : "overview";

    setActiveNavigation(validSection);

    initializeSectionObserver();

}


// ============================================================
// EVENT LISTENERS
// ============================================================

if (sendRequestBtn) {

    sendRequestBtn.addEventListener(
        "click",
        sendChatRequest
    );

}


if (clearConsoleBtn) {

    clearConsoleBtn.addEventListener(
        "click",
        clearConsole
    );

}


if (mobileMenuBtn) {

    mobileMenuBtn.addEventListener(
        "click",
        toggleSidebar
    );

}


if (chatMessage) {

    chatMessage.addEventListener("keydown", event => {

        if (
            event.key === "Enter" &&
            (event.ctrlKey || event.metaKey)
        ) {

            event.preventDefault();

            sendChatRequest();

        }

    });

}


// ============================================================
// ARCHIVE EVENT LISTENERS
// ============================================================

if (archiveFilterBtn) {

    archiveFilterBtn.addEventListener(
        "click",
        filterConversationArchive
    );

}


if (archiveResetBtn) {

    archiveResetBtn.addEventListener(
        "click",
        resetConversationArchiveFilters
    );

}


if (archiveExportBtn) {

    archiveExportBtn.addEventListener(
        "click",
        exportConversationArchive
    );

}


if (archivePrevBtn) {

    archivePrevBtn.addEventListener(
        "click",
        goToPreviousArchivePage
    );

}


if (archiveNextBtn) {

    archiveNextBtn.addEventListener(
        "click",
        goToNextArchivePage
    );

}


// ============================================================
// INITIALIZE DASHBOARD
// ============================================================

document.addEventListener("DOMContentLoaded", () => {

    restoreConversation();

    checkBackendHealth();

    loadConversationArchive();

    initializeSidebarNavigation();

    // Refresh backend health every 30 seconds.
    window.setInterval(
        checkBackendHealth,
        30000
    );

});
