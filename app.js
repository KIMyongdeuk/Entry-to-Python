document.addEventListener('DOMContentLoaded', () => {
    const navLinks = document.querySelectorAll('.nav-links a');
    const contentDisplay = document.getElementById('content-display');
    const mobileMenuBtn = document.getElementById('mobile-menu-btn');
    const sidebar = document.getElementById('sidebar');

    // Setup marked.js with syntax highlighting
    marked.setOptions({
        highlight: function(code, lang) {
            const language = hljs.getLanguage(lang) ? lang : 'plaintext';
            return hljs.highlight(code, { language }).value;
        },
        langPrefix: 'hljs language-',
        gfm: true,
        breaks: true
    });

    // Mobile menu toggle
    mobileMenuBtn.addEventListener('click', () => {
        sidebar.classList.toggle('open');
    });

    // Close sidebar when clicking outside on mobile
    document.addEventListener('click', (e) => {
        if (window.innerWidth <= 768) {
            if (!sidebar.contains(e.target) && e.target !== mobileMenuBtn) {
                sidebar.classList.remove('open');
            }
        }
    });

    // Function to fetch and render markdown
    async function loadContent(filePath) {
        contentDisplay.innerHTML = '<div class="loading-state">로딩 중...</div>';
        
        try {
            const response = await fetch(filePath);
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            const markdown = await response.text();
            
            // Remove previous animation class and force reflow
            contentDisplay.classList.remove('fade-in');
            void contentDisplay.offsetWidth; 
            
            // Render markdown
            contentDisplay.innerHTML = marked.parse(markdown);
            
            // Add animation class
            contentDisplay.classList.add('fade-in');
            
            // Scroll to top
            window.scrollTo({ top: 0, behavior: 'smooth' });
            
        } catch (error) {
            console.error('Error fetching markdown:', error);
            contentDisplay.innerHTML = `
                <div style="text-align:center; padding: 2rem;">
                    <h2>⚠️ 파일을 불러올 수 없습니다.</h2>
                    <p>호스팅 환경(Vercel, GitHub Pages 등)에서 실행 중인지 확인하세요.</p>
                    <p style="font-size: 0.8rem; color: #94a3b8;">Error: ${error.message}</p>
                </div>
            `;
        }
    }

    // Handle navigation clicks
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            
            // Update active state
            navLinks.forEach(l => l.classList.remove('active'));
            link.classList.add('active');
            
            // Close mobile menu
            if (window.innerWidth <= 768) {
                sidebar.classList.remove('open');
            }
            
            // Load content
            const targetFile = link.getAttribute('data-target');
            loadContent(targetFile);
        });
    });

    // Load initial content (README.md)
    loadContent('README.md');
});
