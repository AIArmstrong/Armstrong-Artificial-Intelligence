/**
 * Hearth & Home - Main JavaScript File
 * Professional Real Estate Investment Website
 */

// Utility Functions
const utils = {
    // DOM Helper Functions
    $(selector) {
        return document.querySelector(selector);
    },
    
    $$(selector) {
        return document.querySelectorAll(selector);
    },
    
    // Debounce function for performance
    debounce(func, wait, immediate) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                timeout = null;
                if (!immediate) func(...args);
            };
            const callNow = immediate && !timeout;
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
            if (callNow) func(...args);
        };
    },
    
    // Throttle function for scroll events
    throttle(func, limit) {
        let inThrottle;
        return function() {
            const args = arguments;
            const context = this;
            if (!inThrottle) {
                func.apply(context, args);
                inThrottle = true;
                setTimeout(() => inThrottle = false, limit);
            }
        }
    },
    
    // Smooth scroll to element
    scrollTo(element, offset = 0) {
        const elementPosition = element.offsetTop - offset;
        window.scrollTo({
            top: elementPosition,
            behavior: 'smooth'
        });
    },
    
    // Format phone number
    formatPhone(phone) {
        const cleaned = phone.replace(/\D/g, '');
        const match = cleaned.match(/^(\d{3})(\d{3})(\d{4})$/);
        if (match) {
            return '(' + match[1] + ') ' + match[2] + '-' + match[3];
        }
        return phone;
    },
    
    // Validate email
    validateEmail(email) {
        const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return re.test(email);
    },
    
    // Add loading state to button
    setButtonLoading(button, loading = true) {
        if (loading) {
            button.disabled = true;
            button.dataset.originalText = button.innerHTML;
            button.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processing...';
        } else {
            button.disabled = false;
            button.innerHTML = button.dataset.originalText || button.innerHTML;
        }
    }
};

// Navigation Module
const navigation = {
    init() {
        this.mobileMenu();
        this.stickyHeader();
        this.smoothScroll();
        this.activeLink();
    },
    
    mobileMenu() {
        const toggle = utils.$('#nav-toggle');
        const menu = utils.$('#nav-menu');
        
        if (toggle && menu) {
            toggle.addEventListener('click', () => {
                menu.classList.toggle('active');
                toggle.classList.toggle('active');
                document.body.classList.toggle('menu-open');
            });
            
            // Close menu when clicking outside
            document.addEventListener('click', (e) => {
                if (!menu.contains(e.target) && !toggle.contains(e.target)) {
                    menu.classList.remove('active');
                    toggle.classList.remove('active');
                    document.body.classList.remove('menu-open');
                }
            });
            
            // Close menu when clicking on a link
            utils.$$('.nav-link').forEach(link => {
                link.addEventListener('click', () => {
                    menu.classList.remove('active');
                    toggle.classList.remove('active');
                    document.body.classList.remove('menu-open');
                });
            });
        }
    },
    
    stickyHeader() {
        const header = utils.$('.header');
        if (!header) return;
        
        const scrollHandler = utils.throttle(() => {
            if (window.scrollY > 100) {
                header.classList.add('sticky');
            } else {
                header.classList.remove('sticky');
            }
        }, 100);
        
        window.addEventListener('scroll', scrollHandler);
    },
    
    smoothScroll() {
        utils.$$('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function(e) {
                e.preventDefault();
                const targetId = this.getAttribute('href');
                
                if (targetId === '#') return;
                
                const target = utils.$(targetId);
                if (target) {
                    const headerHeight = utils.$('.header').offsetHeight || 0;
                    utils.scrollTo(target, headerHeight);
                }
            });
        });
    },
    
    activeLink() {
        const sections = utils.$$('section[id]');
        const navLinks = utils.$$('.nav-link');
        
        if (!sections.length || !navLinks.length) return;
        
        const observerOptions = {
            rootMargin: '-50% 0px -50% 0px'
        };
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const id = entry.target.id;
                    navLinks.forEach(link => {
                        link.classList.remove('active');
                        if (link.getAttribute('href') === `#${id}`) {
                            link.classList.add('active');
                        }
                    });
                }
            });
        }, observerOptions);
        
        sections.forEach(section => observer.observe(section));
    }
};

// Forms Module
const forms = {
    init() {
        this.cashOfferForm();
        this.contactForm();
        this.phoneInputs();
    },
    
    cashOfferForm() {
        const form = utils.$('#cash-offer-form');
        if (!form) return;
        
        form.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const button = form.querySelector('button[type="submit"]');
            const formData = new FormData(form);
            const data = Object.fromEntries(formData);
            
            // Validate form
            if (!this.validateForm(data)) {
                this.showNotification('Please fill in all required fields correctly.', 'error');
                return;
            }
            
            // Format phone number
            data.phone = utils.formatPhone(data.phone);
            
            utils.setButtonLoading(button, true);
            
            try {
                // Simulate API call (replace with actual endpoint)
                await this.simulateApiCall();
                
                // Show success message
                this.showNotification('Thank you! We\'ll contact you within 24 hours with your cash offer.', 'success');
                
                // Reset form
                form.reset();
                
                // Track conversion
                if (typeof gtag !== 'undefined') {
                    gtag('event', 'conversion', {
                        'send_to': 'CONVERSION_ID',
                        'value': 1.0,
                        'currency': 'USD'
                    });
                }
                
            } catch (error) {
                this.showNotification('Something went wrong. Please try again or call us directly.', 'error');
                console.error('Form submission error:', error);
            } finally {
                utils.setButtonLoading(button, false);
            }
        });
    },
    
    contactForm() {
        const form = utils.$('#contact-form');
        if (!form) return;
        
        form.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const button = form.querySelector('button[type="submit"]');
            const formData = new FormData(form);
            const data = Object.fromEntries(formData);
            
            // Validate form
            if (!this.validateContactForm(data)) {
                this.showNotification('Please fill in all required fields correctly.', 'error');
                return;
            }
            
            utils.setButtonLoading(button, true);
            
            try {
                // Simulate API call
                await this.simulateApiCall();
                
                // Show success message
                this.showNotification('Message sent! We\'ll get back to you within 24 hours.', 'success');
                
                // Reset form
                form.reset();
                
            } catch (error) {
                this.showNotification('Failed to send message. Please try again.', 'error');
                console.error('Contact form error:', error);
            } finally {
                utils.setButtonLoading(button, false);
            }
        });
    },
    
    phoneInputs() {
        utils.$$('input[type="tel"]').forEach(input => {
            input.addEventListener('input', (e) => {
                let value = e.target.value.replace(/\D/g, '');
                if (value.length > 0) {
                    if (value.length <= 3) {
                        value = `(${value}`;
                    } else if (value.length <= 6) {
                        value = `(${value.slice(0, 3)}) ${value.slice(3)}`;
                    } else {
                        value = `(${value.slice(0, 3)}) ${value.slice(3, 6)}-${value.slice(6, 10)}`;
                    }
                }
                e.target.value = value;
            });
        });
    },
    
    validateForm(data) {
        // Required fields validation
        const required = ['address', 'propertyType', 'condition', 'name', 'phone', 'email', 'timeline'];
        for (let field of required) {
            if (!data[field] || data[field].trim() === '') {
                return false;
            }
        }
        
        // Email validation
        if (!utils.validateEmail(data.email)) {
            return false;
        }
        
        // Phone validation (at least 10 digits)
        const phoneDigits = data.phone.replace(/\D/g, '');
        if (phoneDigits.length < 10) {
            return false;
        }
        
        return true;
    },
    
    validateContactForm(data) {
        // Required fields validation
        const required = ['name', 'phone', 'email'];
        for (let field of required) {
            if (!data[field] || data[field].trim() === '') {
                return false;
            }
        }
        
        // Email validation
        if (!utils.validateEmail(data.email)) {
            return false;
        }
        
        return true;
    },
    
    simulateApiCall() {
        return new Promise((resolve) => {
            setTimeout(resolve, 1500);
        });
    },
    
    showNotification(message, type = 'info') {
        // Remove existing notification
        const existing = utils.$('.notification');
        if (existing) {
            existing.remove();
        }
        
        // Create notification element
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.innerHTML = `
            <div class="notification-content">
                <i class="fas fa-${type === 'success' ? 'check-circle' : 'exclamation-circle'}"></i>
                <span>${message}</span>
            </div>
            <button class="notification-close">
                <i class="fas fa-times"></i>
            </button>
        `;
        
        document.body.appendChild(notification);
        
        // Add show class after a tick for animation
        setTimeout(() => notification.classList.add('show'), 10);
        
        // Close button
        notification.querySelector('.notification-close').addEventListener('click', () => {
            notification.classList.remove('show');
            setTimeout(() => notification.remove(), 300);
        });
        
        // Auto remove after 5 seconds
        setTimeout(() => {
            if (notification.parentNode) {
                notification.classList.remove('show');
                setTimeout(() => notification.remove(), 300);
            }
        }, 5000);
    }
};

// FAQ Module
const faq = {
    init() {
        const faqItems = utils.$$('.faq-item');
        if (!faqItems.length) return;
        
        faqItems.forEach(item => {
            const question = item.querySelector('.faq-question');
            const answer = item.querySelector('.faq-answer');
            
            if (question && answer) {
                question.addEventListener('click', () => {
                    const isOpen = item.classList.contains('active');
                    
                    // Close all other items
                    faqItems.forEach(otherItem => {
                        if (otherItem !== item) {
                            otherItem.classList.remove('active');
                        }
                    });
                    
                    // Toggle current item
                    item.classList.toggle('active');
                    
                    // Update aria-expanded
                    question.setAttribute('aria-expanded', !isOpen);
                });
            }
        });
    }
};

// Counter Animation Module
const counters = {
    init() {
        const counterElements = utils.$$('[data-counter]');
        if (!counterElements.length) return;
        
        const observerOptions = {
            threshold: 0.5
        };
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting && !entry.target.classList.contains('counted')) {
                    this.animateCounter(entry.target);
                    entry.target.classList.add('counted');
                }
            });
        }, observerOptions);
        
        counterElements.forEach(element => observer.observe(element));
    },
    
    animateCounter(element) {
        const target = element.dataset.counter;
        const duration = 2000;
        const start = 0;
        
        // Extract number from target (e.g., "500+" -> 500)
        const numericTarget = parseInt(target.replace(/\D/g, ''));
        if (isNaN(numericTarget)) {
            element.textContent = target;
            return;
        }
        
        const increment = numericTarget / (duration / 16);
        let current = start;
        
        const timer = setInterval(() => {
            current += increment;
            if (current >= numericTarget) {
                current = numericTarget;
                clearInterval(timer);
                element.textContent = target; // Use original target with suffix
            } else {
                element.textContent = Math.floor(current) + target.replace(/\d+/g, '');
            }
        }, 16);
    }
};

// Initialize everything when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    navigation.init();
    forms.init();
    faq.init();
    counters.init();
    
    // Initialize AOS-like reveal animations
    const revealElements = utils.$$('[data-reveal]');
    if (revealElements.length) {
        const revealObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const delay = entry.target.dataset.delay || 0;
                    setTimeout(() => {
                        entry.target.classList.add('revealed');
                    }, delay);
                    revealObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.1 });
        
        revealElements.forEach(el => revealObserver.observe(el));
    }
    
    // Lazy load images
    const images = utils.$$('img[loading="lazy"]');
    if ('loading' in HTMLImageElement.prototype) {
        // Browser supports lazy loading natively
        console.log('Native lazy loading supported');
    } else {
        // Fallback for browsers that don't support lazy loading
        const imageObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src || img.src;
                    imageObserver.unobserve(img);
                }
            });
        });
        
        images.forEach(img => imageObserver.observe(img));
    }
});

// Expose API for external use if needed
window.HearthHome = {
    utils,
    navigation,
    forms,
    faq,
    counters
};