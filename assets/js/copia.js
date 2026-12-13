// I pulsanti "Copia" accanto ai blocchi di configurazione.
// Nascono nascosti (attributo hidden): compaiono solo se il browser sa scrivere negli appunti.
// data-copia = id del blocco <pre> da copiare, data-fatto = il testo che il pulsante mostra per due secondi dopo.
(function () {
  if (!navigator.clipboard) return;
  document.querySelectorAll('[data-copia]').forEach(function (bottone) {
    var blocco = document.getElementById(bottone.getAttribute('data-copia'));
    if (!blocco) return;
    var etichetta = bottone.textContent;
    bottone.hidden = false;
    bottone.addEventListener('click', function () {
      navigator.clipboard.writeText(blocco.textContent.trim() + '\n').then(function () {
        bottone.textContent = bottone.getAttribute('data-fatto');
        setTimeout(function () { bottone.textContent = etichetta; }, 2000);
      });
    });
  });
})();
