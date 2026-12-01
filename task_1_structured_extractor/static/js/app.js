
"use strict";

// ============================================================
// BGIE™ STRUCTURED AI EXTRACTION STUDIO
// Frontend Application
// ============================================================

document.addEventListener("DOMContentLoaded", () => {

    const extractionForm = document.getElementById("extractionForm");

    // The JavaScript is shared by both templates.
    // The extraction controls only exist on the extractor page.
    if (!extractionForm) {
        return;
    }

    // --------------------------------------------------------
    // ELEMENT REFERENCES
    // --------------------------------------------------------

    const documentType = document.getElementById("documentType");
    const documentText = document.getElementById("documentText");

    const characterCount = document.getElementById("characterCount");

    const extractButton = document.getElementById("extractButton");
    const extractButtonText = document.getElementById("extractButtonText");

    const loadSampleButton = document.getElementById("loadSampleButton");
    const clearInputButton = document.getElementById("clearInputButton");

    const extractionStatus = document.getElementById("extractionStatus");
    const resultContainer = document.getElementById("resultContainer");
    const structuredData = document.getElementById("structuredData");
    const jsonOutput = document.getElementById("jsonOutput");

    const errorContainer = document.getElementById("errorContainer");

    const copyJsonButton = document.getElementById("copyJsonButton");
    const downloadJsonButton = document.getElementById("downloadJsonButton");

    let latestResult = null;
    let latestDocumentType = null;


    // --------------------------------------------------------
    // CHARACTER COUNTER
    // --------------------------------------------------------

    function updateCharacterCount() {

        const count = documentText.value.length;

        characterCount.textContent =
            `${count.toLocaleString()} characters`;

    }

    documentText.addEventListener("input", updateCharacterCount);


    // --------------------------------------------------------
    // QUERY STRING DOCUMENT TYPE
    // --------------------------------------------------------

    const parameters = new URLSearchParams(window.location.search);
    const requestedType = parameters.get("type");

    if (["invoice", "resume"].includes(requestedType)) {
        documentType.value = requestedType;
    }


    // --------------------------------------------------------
    // RESET RESULT DISPLAY
    // --------------------------------------------------------

    function resetResults() {

        latestResult = null;
        latestDocumentType = null;

        resultContainer.hidden = true;
        errorContainer.hidden = true;

        extractionStatus.hidden = false;

        extractionStatus.innerHTML = `
            <div class="empty-result-icon">
                <span>JSON</span>
            </div>
            <h4>Ready for Extraction</h4>
            <p>
                Submit a document to generate its
                structured information.
            </p>
        `;

    }


    // --------------------------------------------------------
    // LOADING STATE
    // --------------------------------------------------------

    function setLoading(isLoading) {

        extractButton.disabled = isLoading;
        loadSampleButton.disabled = isLoading;

        if (isLoading) {

            extractButtonText.textContent = "Processing Document...";

        } else {

            extractButtonText.textContent =
                "Extract Document Information";

        }

    }


    // --------------------------------------------------------
    // ERROR DISPLAY
    // --------------------------------------------------------

    function showError(message) {

        errorContainer.textContent = message;
        errorContainer.hidden = false;

        resultContainer.hidden = true;
        extractionStatus.hidden = false;

        extractionStatus.innerHTML = `
            <div class="empty-result-icon">
                <span>!</span>
            </div>
            <h4>Extraction Not Completed</h4>
            <p>Please review the message and try again.</p>
        `;

    }


    // --------------------------------------------------------
    // LOAD SAMPLE DOCUMENT
    // --------------------------------------------------------

    loadSampleButton.addEventListener("click", async () => {

        const selectedType = documentType.value;

        loadSampleButton.disabled = true;

        const originalText = loadSampleButton.textContent;

        loadSampleButton.textContent = "Loading Sample...";

        errorContainer.hidden = true;

        try {

            const response = await fetch(
                `/sample/${encodeURIComponent(selectedType)}`
            );

            const data = await response.json();

            if (!response.ok || data.status !== "success") {

                throw new Error(
                    data.message || "Could not load sample document."
                );

            }

            documentText.value = data.document_text;

            updateCharacterCount();
            resetResults();

        } catch (error) {

            showError(error.message);

        } finally {

            loadSampleButton.disabled = false;
            loadSampleButton.textContent = originalText;

        }

    });


    // --------------------------------------------------------
    // CLEAR DOCUMENT INPUT
    // --------------------------------------------------------

    clearInputButton.addEventListener("click", () => {

        documentText.value = "";

        updateCharacterCount();
        resetResults();

        documentText.focus();

    });


    // --------------------------------------------------------
    // SAFE STRUCTURED DATA RENDERING
    // --------------------------------------------------------

    function formatLabel(value) {

        return String(value)
            .replace(/_/g, " ")
            .replace(/\b\w/g, character => character.toUpperCase());

    }


    function renderValue(value, parent) {

        if (value === null || value === undefined || value === "") {

            const empty = document.createElement("span");

            empty.className = "data-value";
            empty.textContent = "Not provided";

            parent.appendChild(empty);

            return;

        }


        if (Array.isArray(value)) {

            if (value.length === 0) {

                const empty = document.createElement("span");

                empty.className = "data-value";
                empty.textContent = "No entries";

                parent.appendChild(empty);

                return;

            }

            const list = document.createElement("ul");

            list.className = "data-list";

            value.forEach(item => {

                const listItem = document.createElement("li");

                if (item !== null && typeof item === "object") {

                    Object.entries(item).forEach(([key, nestedValue]) => {

                        const detail = document.createElement("div");

                        detail.textContent =
                            `${formatLabel(key)}: ${displayValue(nestedValue)}`;

                        listItem.appendChild(detail);

                    });

                } else {

                    listItem.textContent = String(item);

                }

                list.appendChild(listItem);

            });

            parent.appendChild(list);

            return;

        }


        if (typeof value === "object") {

            const nested = document.createElement("div");

            nested.className = "data-list";

            Object.entries(value).forEach(([key, nestedValue]) => {

                const detail = document.createElement("div");

                detail.textContent =
                    `${formatLabel(key)}: ${displayValue(nestedValue)}`;

                nested.appendChild(detail);

            });

            parent.appendChild(nested);

            return;

        }


        const span = document.createElement("span");

        span.className = "data-value";
        span.textContent = String(value);

        parent.appendChild(span);

    }


    function displayValue(value) {

        if (value === null || value === undefined || value === "") {
            return "Not provided";
        }

        if (Array.isArray(value)) {
            return value.length ? value.map(displayValue).join(", ") : "None";
        }

        if (typeof value === "object") {
            return JSON.stringify(value);
        }

        return String(value);

    }


    function renderStructuredData(data) {

        structuredData.replaceChildren();

        const group = document.createElement("div");

        group.className = "data-group";

        const title = document.createElement("div");

        title.className = "data-group-title";
        title.textContent = "Extracted Document Information";

        group.appendChild(title);

        Object.entries(data).forEach(([key, value]) => {

            const item = document.createElement("div");

            item.className = "data-item";

            const label = document.createElement("span");

            label.className = "data-key";
            label.textContent = formatLabel(key);

            const result = document.createElement("div");

            renderValue(value, result);

            item.appendChild(label);
            item.appendChild(result);

            group.appendChild(item);

        });

        structuredData.appendChild(group);

    }


    // --------------------------------------------------------
    // EXTRACTION FORM SUBMISSION
    // --------------------------------------------------------

    extractionForm.addEventListener("submit", async (event) => {

        event.preventDefault();

        const text = documentText.value.trim();
        const type = documentType.value;

        if (!text) {

            showError("Please enter document text before extraction.");

            return;

        }

        if (!["invoice", "resume"].includes(type)) {

            showError("Please select a supported document type.");

            return;

        }

        resetResults();

        extractionStatus.innerHTML = `
            <div class="empty-result-icon">
                <span>AI</span>
            </div>
            <h4>Processing Your Document</h4>
            <p>
                Google Gemini is analysing the document and
                generating structured information.
                Please wait...
            </p>
        `;

        setLoading(true);

        try {

            const response = await fetch(
                window.BGIE_EXTRACTION_ENDPOINT,
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify({
                        document_type: type,
                        document_text: text
                    })
                }
            );

            const data = await response.json();

            if (!response.ok || data.status !== "success") {

                throw new Error(
                    data.message || "Document extraction failed."
                );

            }

            latestResult = data.result;
            latestDocumentType = data.document_type;

            renderStructuredData(latestResult);

            jsonOutput.textContent =
                JSON.stringify(latestResult, null, 4);

            extractionStatus.hidden = true;
            resultContainer.hidden = false;

            errorContainer.hidden = true;

        } catch (error) {

            showError(error.message);

        } finally {

            setLoading(false);

        }

    });


    // --------------------------------------------------------
    // COPY JSON
    // --------------------------------------------------------

    copyJsonButton.addEventListener("click", async () => {

        if (!latestResult) {
            return;
        }

        const jsonText = JSON.stringify(latestResult, null, 4);

        try {

            await navigator.clipboard.writeText(jsonText);

            copyJsonButton.textContent = "Copied!";

            setTimeout(() => {
                copyJsonButton.textContent = "Copy JSON";
            }, 2000);

        } catch (error) {

            showError(
                "Unable to copy JSON. You can select and copy the preview manually."
            );

        }

    });


    // --------------------------------------------------------
    // DOWNLOAD JSON
    // --------------------------------------------------------

    downloadJsonButton.addEventListener("click", async () => {

        if (!latestResult || !latestDocumentType) {
            return;
        }

        downloadJsonButton.disabled = true;

        const originalText = downloadJsonButton.textContent;

        downloadJsonButton.textContent = "Preparing Download...";

        try {

            const response = await fetch(
                window.BGIE_DOWNLOAD_ENDPOINT,
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify({
                        document_type: latestDocumentType,
                        result: latestResult
                    })
                }
            );

            if (!response.ok) {

                const errorData = await response.json();

                throw new Error(
                    errorData.message || "JSON download failed."
                );

            }

            const blob = await response.blob();

            const downloadUrl = URL.createObjectURL(blob);

            const link = document.createElement("a");

            link.href = downloadUrl;

            link.download =
                `${latestDocumentType}_extraction.json`;

            document.body.appendChild(link);

            link.click();

            link.remove();

            URL.revokeObjectURL(downloadUrl);

        } catch (error) {

            showError(error.message);

        } finally {

            downloadJsonButton.disabled = false;
            downloadJsonButton.textContent = originalText;

        }

    });


    // --------------------------------------------------------
    // INITIAL PAGE STATE
    // --------------------------------------------------------

    updateCharacterCount();

});
