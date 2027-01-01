// Shared UI interactions for Keesha Mortgage Vault
document.addEventListener('DOMContentLoaded', () => {
    const toggleBtn = document.getElementById('mobile-menu-toggle');
    const mobileMenu = document.getElementById('mobile-menu');
    const openIcon = document.getElementById('menu-icon-open');
    const closeIcon = document.getElementById('menu-icon-close');

    if (!toggleBtn || !mobileMenu) {
        return;
    }

    const setMenuOpen = (isOpen) => {
        mobileMenu.classList.toggle('hidden', !isOpen);
        toggleBtn.setAttribute('aria-expanded', String(isOpen));
        if (openIcon && closeIcon) {
            openIcon.classList.toggle('hidden', isOpen);
            closeIcon.classList.toggle('hidden', !isOpen);
        }
    };

    toggleBtn.addEventListener('click', () => {
        const currentlyExpanded = toggleBtn.getAttribute('aria-expanded') === 'true';
        setMenuOpen(!currentlyExpanded);
    });

    // Close mobile menu when pressing Escape
    document.addEventListener('keydown', (event) => {
        if (event.key === 'Escape') {
            setMenuOpen(false);
        }
    });
});
