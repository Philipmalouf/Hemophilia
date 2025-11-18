document.addEventListener('DOMContentLoaded', function() {
    // Mobile Menu Toggle
    const mobileMenuButton = document.getElementById('mobile-menu-button');
    const mobileMenu = document.createElement('ul');
    mobileMenu.classList.add('absolute', 'top-full', 'left-0', 'w-full', 'bg-white', 'shadow-md', 'p-4', 'hidden');

    // Menu Items
    const menuItems = [
        { text: 'Home', href: '#hero' },
        { text: 'About Us', href: '#about' },
        { text: 'What is Hemophilia?', href: '#hemophilia' },
        { text: 'Treatment', href: '#treatment' },
        { text: 'Contact', href: '#contact' }
    ];

    // Create List Items
    menuItems.forEach(item => {
        const li = document.createElement('li');
        const a = document.createElement('a');
        a.href = item.href;
        a.textContent = item.text;
        a.classList.add('block', 'py-2', 'px-4', 'text-gray-800', 'hover:text-red-600', 'hover:bg-gray-100');
        li.appendChild(a);
        mobileMenu.appendChild(li);
    });

    document.getElementById('header').appendChild(mobileMenu);

    // Toggle Menu Visibility
    mobileMenuButton.addEventListener('click', function() {
        mobileMenu.classList.toggle('hidden');
    });
});
