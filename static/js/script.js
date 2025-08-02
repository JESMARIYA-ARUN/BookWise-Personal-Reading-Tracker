// Wait for the full DOM to load before running any scripts
document.addEventListener('DOMContentLoaded', () => {

  // Smooth scroll for in-page navigation links 
  const navLinks = document.querySelectorAll('nav a[href^="#"]');
  navLinks.forEach(link => {
    link.addEventListener('click', (event) => {
      event.preventDefault(); // Prevent default jump behavior
      const targetId = link.getAttribute('href').substring(1); // Remove '#' from href
      const targetElement = document.getElementById(targetId); // Find the target element
      if (targetElement) {
        targetElement.scrollIntoView({
          behavior: 'smooth',
          block: 'start'
        });
      }
    });
  });

  // Animate the hero section when page loads
  const hero = document.querySelector(".hero-content");
  if (hero) {
    hero.classList.add("animate-fade"); // Add a fade-in animation class
  }

  // Variables for book filtering controls
  const searchInput = document.getElementById('search'); // Input box for keyword search
  const statusFilter = document.querySelector('select[name="status_filter"]'); // Dropdown to filter by status
  const bookCards = document.querySelectorAll('.book-card'); // All book card elements

  // ✅ Function to filter books based on search input and selected status
  function filterBooks() {
    const searchValue = searchInput ? searchInput.value.toLowerCase().trim() : '';
    const statusValue = statusFilter ? statusFilter.value : '';

    bookCards.forEach(card => {
      // Match based on search text (title, author, etc.)
      const textMatch = card.innerText.toLowerCase().includes(searchValue);

      // Extract the 'Status' value from within the card
      const statusParagraph = Array.from(card.querySelectorAll('p')).find(p => p.innerText.startsWith('Status:'));
      const statusText = statusParagraph ? statusParagraph.innerText.replace('Status:', '').trim() : '';

      // Match based on status dropdown selection
      const statusMatch = !statusValue || statusText === statusValue;

      // Show or hide card based on match results
      card.style.display = (textMatch && statusMatch) ? 'block' : 'none';
    });
  }

  // Function to toggle the visibility of the status form for a specific book
  window.toggleStatusForm = function(index) {
    // First, hide all status forms
    document.querySelectorAll('.status-form').forEach(form => {
      if (!form.classList.contains('hidden')) {
        form.classList.add('hidden');
      }
    });

    // Then toggle the clicked form
    const form = document.getElementById(`status-form-${index}`);
    if (form) {
      form.classList.toggle('hidden'); // Toggle 'hidden' class to show/hide
    }
  }

  // Add live event listeners to apply filters as the user types or selects a filter
  if (searchInput) searchInput.addEventListener('input', filterBooks);
  if (statusFilter) statusFilter.addEventListener('change', filterBooks);

  // Apply filter logic on page load (especially useful if filter was pre-selected)
  filterBooks();

  // Simple front-end form validation for contact form
  const contactForm = document.getElementById("contact-form");
  if (contactForm) {
    contactForm.addEventListener("submit", function (e) {
      // Trim input values to avoid empty spaces being accepted
      const name = document.getElementById("name").value.trim();
      const email = document.getElementById("email").value.trim();
      const subject = document.getElementById("subject").value.trim();
      const message = document.getElementById("message").value.trim();

      // If any field is empty, prevent submission and alert the user
      if (!name || !email || !subject || !message) {
        e.preventDefault();
        alert("Please fill in all fields before submitting.");
      }
    });
  }

});
