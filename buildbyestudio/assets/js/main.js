// Main JS for BuildByTestudio static site
// - Handles basic form validation
// - Placeholder hooks for future enhancements (e.g., modal gallery)

(function () {
  "use strict";

  function ready(fn) {
    if (document.readyState === "complete" || document.readyState === "interactive") {
      setTimeout(fn, 0);
    } else {
      document.addEventListener("DOMContentLoaded", fn);
    }
  }

  function validateEmailInput(fieldWrapper, input, errorId) {
    if (!input) return true;
    var value = input.value.trim();
    var errorEl = errorId ? document.getElementById(errorId) : null;
    var isValid = !!value && /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(value);

    if (!isValid) {
      if (fieldWrapper) fieldWrapper.classList.add("field--error");
      if (errorEl) errorEl.style.display = "block";
    } else {
      if (fieldWrapper) fieldWrapper.classList.remove("field--error");
      if (errorEl) errorEl.style.display = "none";
    }

    return isValid;
  }

  ready(function () {
    // Dynamic year in footer
    var yearEl = document.getElementById("year");
    if (yearEl) {
      yearEl.textContent = String(new Date().getFullYear());
    }

    // Lead magnet form
    var leadForm = document.getElementById("lead-magnet-form");
    if (leadForm) {
      leadForm.addEventListener("submit", function (e) {
        e.preventDefault();
        var emailInput = document.getElementById("lead-email");
        var fieldWrapper = emailInput ? emailInput.closest(".field") : null;
        var isValid = validateEmailInput(fieldWrapper, emailInput, "lead-email-error");
        if (!isValid) return;
        alert("Thanks! Please check your inbox shortly for the photo selection tips.");
        leadForm.reset();
      });
    }

    // Quick preview form (home page)
    var previewForm = document.getElementById("quick-preview-form");
    if (previewForm) {
      previewForm.addEventListener("submit", function (e) {
        e.preventDefault();
        var emailInput = document.getElementById("preview-email");
        var fieldWrapper = emailInput ? emailInput.closest(".field") : null;
        var isValid = validateEmailInput(fieldWrapper, emailInput, "preview-email-error");
        if (!isValid) return;
        alert("Thank you! We will review your notes and get back with style suggestions and a quote.");
        previewForm.reset();
      });
    }

    // Contact form (contact page)
    var contactForm = document.getElementById("contact-form");
    if (contactForm) {
      contactForm.addEventListener("submit", function (e) {
        e.preventDefault();
        var nameInput = document.getElementById("contact-name");
        var emailInput = document.getElementById("contact-email");
        var messageInput = document.getElementById("contact-message");

        var validName = !!(nameInput && nameInput.value.trim());
        var validMessage = !!(messageInput && messageInput.value.trim());
        var validEmail = validateEmailInput(
          emailInput ? emailInput.closest(".field") : null,
          emailInput,
          "contact-email-error"
        );

        if (!validName) {
          var nameField = nameInput ? nameInput.closest(".field") : null;
          if (nameField) nameField.classList.add("field--error");
        }
        if (!validMessage) {
          var messageField = messageInput ? messageInput.closest(".field") : null;
          if (messageField) messageField.classList.add("field--error");
        }

        if (!(validName && validMessage && validEmail)) {
          return;
        }

        // For static hosting, mimic a success flow by redirecting with a query string.
        // If you add a real form handler later, replace this redirect with a normal submit.
        window.location.href = "/contact/?success=1";
      });
    }

    // Simple contact success message handler
    var contactSuccess = document.getElementById("contact-success");
    if (contactSuccess && window.location.search.indexOf("success=1") !== -1) {
      contactSuccess.style.display = "block";
    }
  });
})();

