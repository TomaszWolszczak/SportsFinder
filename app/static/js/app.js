// Auto-submit filter form on select change
document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("filterForm");
  if (!form) return;

  form.querySelectorAll("select").forEach((sel) => {
    sel.addEventListener("change", () => form.submit());
  });
});
