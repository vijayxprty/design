(() => {
  let theme = 'dark';
  try {
    const saved = localStorage.getItem('design-studio-theme');
    if (saved === 'light' || saved === 'dark') {
      theme = saved;
    } else if (localStorage.getItem('vijay-theme') === 'day') {
      theme = 'light';
    }
  } catch (error) {
    // Use the default if browser storage is unavailable.
  }
  document.documentElement.dataset.theme = theme;
})();
