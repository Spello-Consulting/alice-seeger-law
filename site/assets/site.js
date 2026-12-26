{
  const btn = document.querySelector('.menu'), nav = document.querySelector('.top nav');
  btn.addEventListener('click', () => {
    btn.setAttribute('aria-expanded', nav.classList.toggle('open'));
  });

  // Who inherits without a will: general rules of ORS 112.025 to 112.055.
  const form = document.querySelector('#heirs');
  if (form) {
    const out = document.querySelector('#heirs-out');
    const pick = n => form.elements[n].value;
    const show = (id, on) => { document.getElementById(id).hidden = !on; };
    const answer = () => {
      const st = pick('status'), married = st === 'married';
      const kids = married ? pick('mkids') : pick('kids');
      const none = kids === 'none';
      show('q-mkids', married); show('q-kids', !married);
      show('q-parents', !married && none);
      show('q-sibs', !married && none && pick('parents') === 'no');
      const alone = st === 'partner' ? ' The partner you live with receives nothing, however long you have been together.' : '';
      if (married && kids === 'other') return ['Your spouse gets half. Your children share the rest.', [['Spouse', 50], ['All your children', 50]], 'This is the general rule when any of your children are from another relationship. It may not be the split you would choose.'];
      if (married) return ['Your spouse receives everything.', [['Spouse', 100]], none ? 'Parents, siblings, friends and charities receive nothing.' : 'Nothing is set aside for the children, and no guardian or trustee has been chosen if you both die.'];
      if (!none) return ['Your children receive everything.', [['Children', 100]], 'If a child has died before you, that child’s own children share their portion.' + alone];
      if (pick('parents') === 'yes') return ['Your parents receive everything.', [['Parents', 100]], 'Siblings, friends and charities receive nothing.' + alone];
      if (pick('sibs') === 'yes') return ['Your brothers and sisters share everything.', [['Brothers and sisters', 100]], 'If one has died, their children generally share that portion.' + alone];
      return ['The state looks for more distant relatives.', [['Distant relatives, if found', 100]], 'If none can be found, the State of Oregon takes your money, home and belongings.' + alone];
    };
    const draw = () => {
      const [title, shares, note] = answer();
      const h = document.createElement('h3'), bar = document.createElement('div'), p = document.createElement('p');
      h.textContent = title; p.textContent = note; bar.className = 'share';
      for (const [who, pct] of shares) {
        const d = document.createElement('div');
        d.style.width = pct + '%'; d.textContent = `${who} ${pct}%`; bar.append(d);
      }
      out.replaceChildren(h, bar, p);
    };
    form.addEventListener('change', draw); draw();
  }
}
