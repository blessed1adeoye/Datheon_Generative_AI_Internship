
/* ==========================================================
   BGIE AI INNOVATION HUB
   Main JavaScript
   ========================================================== */

document.addEventListener("DOMContentLoaded", function () {

    // Close the mobile navigation after selecting a link.
    const navigationLinks = document.querySelectorAll(
        ".navbar-collapse .nav-link"
    );

    const navigationMenu = document.querySelector(
        ".navbar-collapse"
    );

    navigationLinks.forEach(function (link) {

        link.addEventListener("click", function () {

            if (
                navigationMenu &&
                navigationMenu.classList.contains("show")
            ) {
                const collapse = bootstrap.Collapse.getOrCreateInstance(
                    navigationMenu
                );

                collapse.hide();
            }

        });

    });


    // Add a subtle shadow to the navbar when scrolling.
    const navbar = document.querySelector(".main-navbar");

    function updateNavbar() {

        if (!navbar) return;

        if (window.scrollY > 30) {
            navbar.classList.add("navbar-scrolled");
        } else {
            navbar.classList.remove("navbar-scrolled");
        }

    }

    window.addEventListener("scroll", updateNavbar);

    updateNavbar();


    // Reveal elements as they enter the viewport.
    const revealElements = document.querySelectorAll(
        ".project-card, .stat-card, .specialisation-card, " +
        ".detail-section, .architecture-card"
    );

    if ("IntersectionObserver" in window) {

        const observer = new IntersectionObserver(
            function (entries, observerInstance) {

                entries.forEach(function (entry) {

                    if (entry.isIntersecting) {
                        entry.target.classList.add("is-visible");
                        observerInstance.unobserve(entry.target);
                    }

                });

            },
            {
                threshold: 0.12
            }
        );

        revealElements.forEach(function (element) {

            element.classList.add("reveal-on-scroll");
            observer.observe(element);

        });

    } else {

        revealElements.forEach(function (element) {
            element.classList.add("is-visible");
        });

    }

});
