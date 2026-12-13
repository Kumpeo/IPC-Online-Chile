// Ejecutar en cua_repl con una pestaña `tab` ya localizada por el usuario.
// No inicia sesión, selecciona direcciones ni realiza solicitudes fuera de la UI.
// Selectores verificados en el DOM de super.lider.cl el 20-10-2026.
// Muestra intencional: primeras 10 tarjetas cuyo título comienza con Arroz,
// excluyendo Arroz Preparado. No equivale a la categoría INE ni a un censo.
let capturedCards = await tab.playwright
  .locator('div[role="group"][data-dca-id]')
  .evaluateAll(cards => cards.map(card => ({
    id_fuente: card.getAttribute('data-dca-id'),
    descripcion: card.querySelector('[data-automation-id="product-title"]')?.textContent?.trim() || '',
    marca: card.querySelector('div.mb1.mt2.b.f6.black.mr1.lh-copy')?.textContent?.trim() || '',
    url_producto: card.querySelector('a[href*="/ip/"]')?.getAttribute('href') || '',
    texto_tarjeta: card.innerText,
  })).filter(p => /^Arroz\b/i.test(p.descripcion) && !/\bpreparado\b/i.test(p.descripcion)).slice(0, 10));
nodeRepl.write(JSON.stringify(capturedCards, null, 2));
