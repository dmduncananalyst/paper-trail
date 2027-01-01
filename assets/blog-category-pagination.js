(() => {
  const archive = document.querySelector('[data-category-page]');
  if (!archive) return;
  const mobile = matchMedia('(width < 600px)');
  const compact = matchMedia('(width <= 617px)');
  const cards = archive.querySelector('.pt-category-articles');
  const pages = archive.querySelector('.pt-category-pages');
  const page = Number(archive.dataset.categoryPage);
  const base = archive.dataset.categoryRoute;
  const route = number => base + (number === 1 ? '' : '-page-' + number) + '.html';

  function render() {
    const layout = archive.querySelector(mobile.matches ? '[data-mobile-cards]' : '[data-desktop-cards]');
    if (!layout) return;
    const total = Number(layout.dataset.pages);
    if (page > total) {
      location.replace(new URL(route(total), document.baseURI).href);
      return;
    }
    const articles = layout.content.cloneNode(true);
    if (compact.matches) {
      for (const photo of articles.querySelectorAll('.blog-story > img')) {
        photo.style.removeProperty('object-fit');
      }
    }
    if (mobile.matches) {
      // Retain in-flight image requests when the phone and desktop slices overlap.
      const key = card => card.querySelector('a[href]').href;
      const existing = new Map([...cards.children].map(card => [key(card), card]));
      const desired = [...articles.children].map(card => existing.get(key(card)) || card);
      desired.forEach((card, i) => {
        const image = card.querySelector('img');
        if (image) {
          image.style.removeProperty('object-fit');
          if (i === 0) {
            image.loading = 'eager';
            image.fetchPriority = 'high';
            image.decoding = 'sync';
          }
        }
        if (cards.children[i] !== card) cards.insertBefore(card, cards.children[i] || null);
      });
      while (cards.children.length > desired.length) cards.lastElementChild.remove();
    } else cards.replaceChildren(articles);
    pages.replaceChildren();
    pages.hidden = total < 2;
    if (pages.hidden) return;
    const addLink = (number, title, current = false) => {
      const link = document.createElement('a');
      link.href = route(number);
      link.textContent = title;
      if (current) link.setAttribute('aria-current', 'page');
      pages.append(link);
    };
    if (page > 1) addLink(page - 1, pages.dataset.previous);
    for (let number = 1; number <= total; number++) addLink(number, number, number === page);
    if (page < total) addLink(page + 1, pages.dataset.next);
  }

  mobile.addEventListener('change', render);
  compact.addEventListener('change', render);
  render();
})();
