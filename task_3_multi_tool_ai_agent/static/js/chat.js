
document.addEventListener("DOMContentLoaded", function () {

    // -----------------------------------------------------
    // ELEMENT REFERENCES
    // -----------------------------------------------------

    const chatForm = document.getElementById("chatForm");
    const questionInput = document.getElementById("questionInput");
    const chatMessages = document.getElementById("chatMessages");
    const sendButton = document.getElementById("sendButton");
    const sendButtonText = document.getElementById("sendButtonText");
    const sendSpinner = document.getElementById("sendSpinner");
    const clearChatButton = document.getElementById("clearChat");
    const suggestionArea = document.getElementById("suggestionArea");

    if (!chatForm || !questionInput || !chatMessages) {
        return;
    }


    // -----------------------------------------------------
    // WELCOME MESSAGE
    // -----------------------------------------------------

    const welcomeMessage = `
        <div class="message-row assistant-row">
            <div class="message-avatar">✦</div>

            <div class="message-content">
                <div class="message-bubble assistant-bubble">
                    <p class="mb-2">
                        Hello! Welcome to the
                        <strong>BGIE™ Healthcare Multi-Tool AI Agent.</strong>
                    </p>

                    <p class="mb-0">
                        I'm here to help you with Health Information
                        Management, healthcare knowledge, mathematical
                        calculations and general questions.
                    </p>
                </div>

                <small class="message-time">BGIE AI Assistant</small>
            </div>
        </div>
    `;


    // -----------------------------------------------------
    // HTML ESCAPING
    // -----------------------------------------------------

    function escapeHTML(text) {

        return String(text).replace(/[&<>"']/g, function (character) {

            const entities = {
                "&": "&amp;",
                "<": "&lt;",
                ">": "&gt;",
                '"': "&quot;",
                "'": "&#039;"
            };

            return entities[character];
        });
    }


    // -----------------------------------------------------
    // NORMALISE MARKDOWN
    // -----------------------------------------------------

    function normalizeMarkdown(text) {

        return String(text || "")
            .replace(/\r\n/g, "\n")
            .replace(/\r/g, "\n")

            // Handle escaped Markdown symbols from AI responses.
            .replace(/\\([*_`#~])/g, "$1")
            .trim();
    }


    // -----------------------------------------------------
    // INLINE MARKDOWN RENDERER
    // -----------------------------------------------------

    function renderInlineMarkdown(text) {

        let safeText = escapeHTML(text);

        // Inline code.
        safeText = safeText.replace(
            /`([^`\n]+)`/g,
            "<code>$1</code>"
        );

        // Bold text.
        safeText = safeText.replace(
            /\*\*(.+?)\*\*/g,
            "<strong>$1</strong>"
        );

        safeText = safeText.replace(
            /__(.+?)__/g,
            "<strong>$1</strong>"
        );

        // Italic text.
        safeText = safeText.replace(
            /(^|[^\*])\*([^\*\n]+)\*(?!\*)/g,
            "$1<em>$2</em>"
        );

        safeText = safeText.replace(
            /(^|[^_])_([^_\n]+)_(?!_)/g,
            "$1<em>$2</em>"
        );

        // Strikethrough.
        safeText = safeText.replace(
            /~~(.+?)~~/g,
            "<del>$1</del>"
        );

        return safeText;
    }


    // -----------------------------------------------------
    // BLOCK MARKDOWN RENDERER
    // -----------------------------------------------------

    function renderMarkdown(message) {

        const normalized = normalizeMarkdown(message);

        if (!normalized) {
            return "<p>No response was provided.</p>";
        }

        const lines = normalized.split("\n");

        const output = [];

        let paragraph = [];
        let listItems = [];
        let listType = null;
        let codeLines = [];
        let insideCodeBlock = false;


        function flushParagraph() {

            if (paragraph.length > 0) {

                output.push(
                    "<p>" +
                    paragraph.map(renderInlineMarkdown).join("<br>") +
                    "</p>"
                );

                paragraph = [];
            }
        }


        function flushList() {

            if (listItems.length > 0) {

                const tag = listType === "ordered" ? "ol" : "ul";

                output.push(
                    `<${tag}>` +
                    listItems.map(function (item) {
                        return `<li>${renderInlineMarkdown(item)}</li>`;
                    }).join("") +
                    `</${tag}>`
                );

                listItems = [];
                listType = null;
            }
        }


        function flushCodeBlock() {

            output.push(
                "<pre><code>" +
                escapeHTML(codeLines.join("\n")) +
                "</code></pre>"
            );

            codeLines = [];
        }


        // Process each line.
        for (const line of lines) {

            const trimmed = line.trim();

            // Fenced code blocks.
            if (trimmed.startsWith("```")) {

                flushParagraph();
                flushList();

                if (insideCodeBlock) {
                    flushCodeBlock();
                    insideCodeBlock = false;
                } else {
                    insideCodeBlock = true;
                }

                continue;
            }


            if (insideCodeBlock) {
                codeLines.push(line);
                continue;
            }


            // Empty lines separate blocks.
            if (!trimmed) {

                flushParagraph();
                flushList();

                continue;
            }


            // Markdown headings.
            const headingMatch = trimmed.match(/^(#{1,6})\s+(.+)$/);

            if (headingMatch) {

                flushParagraph();
                flushList();

                const level = headingMatch[1].length;

                output.push(
                    `<h${level}>${renderInlineMarkdown(headingMatch[2])}</h${level}>`
                );

                continue;
            }


            // Unordered list items.
            const unorderedMatch = trimmed.match(/^[-*+]\s+(.+)$/);

            if (unorderedMatch) {

                flushParagraph();

                if (listType !== "unordered") {
                    flushList();
                    listType = "unordered";
                }

                listItems.push(unorderedMatch[1]);

                continue;
            }


            // Ordered list items.
            const orderedMatch = trimmed.match(/^\d+[.)]\s+(.+)$/);

            if (orderedMatch) {

                flushParagraph();

                if (listType !== "ordered") {
                    flushList();
                    listType = "ordered";
                }

                listItems.push(orderedMatch[1]);

                continue;
            }


            // Blockquotes.
            const quoteMatch = trimmed.match(/^>\s?(.*)$/);

            if (quoteMatch) {

                flushParagraph();
                flushList();

                output.push(
                    "<blockquote>" +
                    renderInlineMarkdown(quoteMatch[1]) +
                    "</blockquote>"
                );

                continue;
            }


            // Horizontal rules.
            if (/^([-*_]){3,}$/.test(trimmed)) {

                flushParagraph();
                flushList();

                output.push("<hr>");

                continue;
            }


            // Regular paragraph content.
            flushList();
            paragraph.push(trimmed);
        }


        // Flush remaining content.
        flushParagraph();
        flushList();

        if (insideCodeBlock) {
            flushCodeBlock();
        }

        return output.join("");
    }


    // -----------------------------------------------------
    // SCROLL TO LATEST MESSAGE
    // -----------------------------------------------------

    function scrollToBottom() {

        chatMessages.scrollTop = chatMessages.scrollHeight;
    }


    // -----------------------------------------------------
    // DISPLAY USER MESSAGE
    // -----------------------------------------------------

    function addUserMessage(message) {

        const row = document.createElement("div");

        row.className = "message-row user-row";

        row.innerHTML = `
            <div class="message-content">
                <div class="message-bubble user-bubble">
                    ${escapeHTML(message).replace(/\n/g, "<br>")}
                </div>

                <small class="message-time">You</small>
            </div>
        `;

        chatMessages.appendChild(row);

        scrollToBottom();
    }


    // -----------------------------------------------------
    // DISPLAY AI RESPONSE
    // -----------------------------------------------------

    function addAssistantMessage(message) {

        const row = document.createElement("div");

        row.className = "message-row assistant-row";

        row.innerHTML = `
            <div class="message-avatar">✦</div>

            <div class="message-content">

                <div class="message-bubble assistant-bubble"></div>

                <small class="message-time">
                    BGIE AI Assistant
                </small>

            </div>
        `;

        const bubble = row.querySelector(".assistant-bubble");

        // Render only escaped and controlled Markdown HTML.
        bubble.innerHTML = renderMarkdown(message);

        chatMessages.appendChild(row);

        scrollToBottom();
    }


    // -----------------------------------------------------
    // LOADING STATE
    // -----------------------------------------------------

    function setLoading(isLoading) {

        if (sendButton) {
            sendButton.disabled = isLoading;
        }

        questionInput.disabled = isLoading;

        if (sendButtonText) {
            sendButtonText.classList.toggle("d-none", isLoading);
        }

        if (sendSpinner) {
            sendSpinner.classList.toggle("d-none", !isLoading);
        }

        if (sendButton) {
            sendButton.setAttribute(
                "aria-label",
                isLoading ? "Processing question" : "Send message"
            );
        }
    }


    // -----------------------------------------------------
    // SEND QUESTION TO FLASK API
    // -----------------------------------------------------

    async function sendQuestion(question) {

        if (!question || !question.trim() || questionInput.disabled) {
            return;
        }

        addUserMessage(question);

        questionInput.value = "";
        questionInput.style.height = "auto";

        if (suggestionArea) {
            suggestionArea.classList.add("d-none");
        }

        setLoading(true);

        try {

            const response = await fetch("/chat", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    question: question.trim()
                })

            });

            const data = await response.json();

            if (!response.ok || data.status !== "success") {

                throw new Error(
                    data.message || "Unable to process your question."
                );
            }

            addAssistantMessage(data.answer);

        } catch (error) {

            console.error("BGIE Chat Error:", error);

            addAssistantMessage(
                "I'm sorry, I couldn't process your request. " +
                "Please check your connection and try again."
            );

        } finally {

            setLoading(false);
            questionInput.focus();

        }
    }


    // -----------------------------------------------------
    // CHAT FORM SUBMISSION
    // -----------------------------------------------------

    chatForm.addEventListener("submit", function (event) {

        event.preventDefault();

        const question = questionInput.value.trim();

        sendQuestion(question);

    });


    // -----------------------------------------------------
    // ENTER KEY TO SEND
    // SHIFT + ENTER FOR NEW LINE
    // -----------------------------------------------------

    questionInput.addEventListener("keydown", function (event) {

        if (event.key === "Enter" && !event.shiftKey) {

            event.preventDefault();

            chatForm.requestSubmit();

        }

    });


    // -----------------------------------------------------
    // AUTO-RESIZE TEXTAREA
    // -----------------------------------------------------

    questionInput.addEventListener("input", function () {

        questionInput.style.height = "auto";

        questionInput.style.height =
            Math.min(questionInput.scrollHeight, 120) + "px";

    });


    // -----------------------------------------------------
    // SUGGESTED QUESTIONS
    // -----------------------------------------------------

    document.querySelectorAll(".suggestion-btn").forEach(function (button) {

        button.addEventListener("click", function () {

            const question = button.dataset.question;

            sendQuestion(question);

        });

    });


    // -----------------------------------------------------
    // CLEAR CONVERSATION
    // -----------------------------------------------------

    if (clearChatButton) {

        clearChatButton.addEventListener("click", function () {

            chatMessages.innerHTML = welcomeMessage;

            questionInput.value = "";
            questionInput.style.height = "auto";

            if (suggestionArea) {
                suggestionArea.classList.remove("d-none");
            }

            questionInput.focus();

        });
    }

});
