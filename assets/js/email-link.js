// Opens the visitor's email app when an "Email" button is clicked.
// The address is stored in two halves on the button (data-user and data-domain)
// so it never shows on hover the way a mailto: link does.
document.querySelectorAll('.email-link').forEach((button) => {
  button.addEventListener('click', () => {
    const { user, domain } = button.dataset;
    window.location.href = `mailto:${user}@${domain}`;
  });
});
