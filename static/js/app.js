(function () {
    const root = document.documentElement;
    const savedTheme = localStorage.getItem('student-theme');
    if (savedTheme) root.setAttribute('data-theme', savedTheme);

    const themeToggle = document.getElementById('themeToggle');
    if (themeToggle) {
        const themeIcon = themeToggle.querySelector('i');
        const updateIcon = () => {
            themeIcon.className = root.getAttribute('data-theme') === 'dark'
                ? 'bi bi-sun'
                : 'bi bi-moon-stars';
        };
        updateIcon();
        themeToggle.addEventListener('click', function () {
            const nextTheme = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
            root.setAttribute('data-theme', nextTheme);
            localStorage.setItem('student-theme', nextTheme);
            updateIcon();
        });
    }

    const welcome = document.getElementById('welcomeScreen');
    const getStarted = document.getElementById('getStarted');
    if (welcome && getStarted) {
        getStarted.addEventListener('click', function () {
            try {
                sessionStorage.setItem('studentManagementWelcomeSeen', 'true');
            } catch (error) {}

            welcome.classList.add('is-hidden');
            const dashboardUrl = welcome.getAttribute('data-dashboard-url') || '/';
            window.setTimeout(function () {
                window.location.assign(dashboardUrl);
            }, 650);
        });
    }

    const sidebar = document.getElementById('sidebar');
    const sidebarToggle = document.getElementById('sidebarToggle');
    const sidebarBackdrop = document.getElementById('sidebarBackdrop');
    function closeSidebar() {
        if (sidebar) sidebar.classList.remove('open');
        if (sidebarBackdrop) sidebarBackdrop.classList.remove('open');
    }
    if (sidebarToggle) {
        sidebarToggle.addEventListener('click', function () {
            sidebar.classList.toggle('open');
            sidebarBackdrop.classList.toggle('open');
        });
    }
    if (sidebarBackdrop) sidebarBackdrop.addEventListener('click', closeSidebar);

    document.querySelectorAll('[data-counter]').forEach(function (element) {
        const target = Number(element.dataset.counter || 0);
        const decimals = Number(element.dataset.decimals || 0);
        const duration = 700;
        const start = performance.now();
        function tick(now) {
            const progress = Math.min((now - start) / duration, 1);
            const eased = 1 - Math.pow(1 - progress, 3);
            element.textContent = (target * eased).toFixed(decimals);
            if (progress < 1) requestAnimationFrame(tick);
        }
        requestAnimationFrame(tick);
    });

    const deleteModal = document.getElementById('deleteModal');
    if (deleteModal) {
        deleteModal.addEventListener('show.bs.modal', function (event) {
            const button = event.relatedTarget;
            const studentName = button.getAttribute('data-student-name');
            const deleteUrl = button.getAttribute('data-delete-url');
            document.getElementById('deleteStudentName').textContent = studentName;
            document.getElementById('deleteForm').setAttribute('action', deleteUrl);
        });
    }
})();
