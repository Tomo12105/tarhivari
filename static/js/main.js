window.addEventListener('DOMContentLoaded', function() {
    const stickyHeader = document.getElementById('stickyHeader');
    const mainHeader = document.getElementById('mainHeader');
    
    if (!stickyHeader || !mainHeader) {
        console.error('Headers not found');
        return;
    }
    
    const headerHeight = mainHeader.offsetHeight;
    
    window.addEventListener('scroll', function() {
        if (window.scrollY > headerHeight - 50) {
            stickyHeader.classList.add('show');
        } else {
            stickyHeader.classList.remove('show');
        }
    });
    
    console.log('Sticky header initialized, header height:', headerHeight);
});
