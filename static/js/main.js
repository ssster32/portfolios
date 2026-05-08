document.addEventListener("DOMContentLoaded", () => {
  const workTypeField = document.querySelector('[name="work_type"]');
  const workTypePanels = document.querySelectorAll("[data-work-type-panel]");

  function syncWorkTypePanels() {
    if (!workTypeField || workTypePanels.length === 0) {
      return;
    }
    workTypePanels.forEach((panel) => {
      const isActive = panel.dataset.workTypePanel === workTypeField.value;
      panel.classList.toggle("work-type-panel-muted", !isActive);
    });
  }

  if (workTypeField) {
    workTypeField.addEventListener("change", syncWorkTypePanels);
    syncWorkTypePanels();
  }

  document.querySelectorAll("form[data-confirm-message]").forEach((form) => {
    form.addEventListener("submit", (event) => {
      const message = form.getAttribute("data-confirm-message");
      if (message && !window.confirm(message)) {
        event.preventDefault();
      }
    });
  });
});
