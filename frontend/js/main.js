document.addEventListener('DOMContentLoaded', () => {
    // 1. Mobile Menu Toggle Logic
    const menuToggle = document.getElementById('menuToggle');
    const navbar = document.getElementById('navbar');
    
    if (menuToggle && navbar) {
        menuToggle.addEventListener('click', () => {
            navbar.classList.toggle('open');
            // Toggle hamburger animation state if needed
            const spans = menuToggle.querySelectorAll('span');
            if (navbar.classList.contains('open')) {
                spans[0].style.transform = 'rotate(45deg) translate(5px, 5px)';
                spans[1].style.opacity = '0';
                spans[2].style.transform = 'rotate(-45deg) translate(6px, -6px)';
            } else {
                spans[0].style.transform = 'none';
                spans[1].style.opacity = '1';
                spans[2].style.transform = 'none';
            }
        });
    }

    // 2. Toast Notification Function
    const showToast = (message, type = 'success') => {
        const container = document.getElementById('toastContainer');
        if (!container) return;

        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        toast.innerHTML = `
            <span>${message}</span>
            <span class="toast-close" style="cursor:pointer; font-weight:bold; margin-left: 1rem;">&times;</span>
        `;

        container.appendChild(toast);

        // Close on click
        toast.querySelector('.toast-close').addEventListener('click', () => {
            removeToast(toast);
        });

        // Auto close after 4 seconds
        setTimeout(() => {
            removeToast(toast);
        }, 4000);
    };

    const removeToast = (toast) => {
        toast.classList.add('hide');
        toast.addEventListener('animationend', () => {
            toast.remove();
        });
    };

    // 3. Contact Form Submission Logic (Asynchronous REST API Integration)
    const contactForm = document.getElementById('contactForm');
    const submitBtn = document.getElementById('submitBtn');

    if (contactForm && submitBtn) {
        contactForm.addEventListener('submit', async (e) => {
            e.preventDefault();

            // Fetch input elements
            const nameInput = document.getElementById('name');
            const emailInput = document.getElementById('email');
            const subjectInput = document.getElementById('subject');
            const messageInput = document.getElementById('message');

            const name = nameInput.value.trim();
            const email = emailInput.value.trim();
            const subject = subjectInput.value.trim();
            const message = messageInput.value.trim();

            // Client-side Validation Checks
            if (!name) {
                showToast('Please enter your name.', 'error');
                nameInput.focus();
                return;
            }
            if (!email) {
                showToast('Please enter your email.', 'error');
                emailInput.focus();
                return;
            }
            // Basic Email Regex
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!emailRegex.test(email)) {
                showToast('Please enter a valid email address.', 'error');
                emailInput.focus();
                return;
            }
            if (!subject) {
                showToast('Please enter a subject.', 'error');
                subjectInput.focus();
                return;
            }
            if (!message) {
                showToast('Please enter your message.', 'error');
                messageInput.focus();
                return;
            }

            // Save original button content and set loading state
            const originalBtnText = submitBtn.textContent;
            submitBtn.disabled = true;
            submitBtn.innerHTML = '<span class="spinner"></span> Sending...';

            try {
                // Post to Flask MVC REST API controller endpoint
                const response = await fetch('/api/contact', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ name, email, subject, message })
                });

                const result = await response.json();

                if (response.ok && result.success) {
                    showToast(result.message || 'Message sent successfully!', 'success');
                    contactForm.reset();
                } else {
                    showToast(result.error || 'Failed to send message. Please try again.', 'error');
                }
            } catch (error) {
                console.error('Submission error:', error);
                showToast('An unexpected error occurred. Please check your connection.', 'error');
            } finally {
                // Restore button state
                submitBtn.disabled = false;
                submitBtn.textContent = originalBtnText;
            }
        });
    }

    // 4. Skills Progress Animations on Load
    const progressBars = document.querySelectorAll('.skill-progress');
    // Animate progress width trigger
    progressBars.forEach(bar => {
        const targetWidth = bar.style.width;
        bar.style.width = '0';
        setTimeout(() => {
            bar.style.width = targetWidth;
        }, 100);
    });
});
