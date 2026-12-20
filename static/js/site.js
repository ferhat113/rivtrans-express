// Champ date : texte avec indication (jj/mm/aaaa) au repos, sélecteur de date natif au clic.
(function () {
  document.querySelectorAll('[data-date-field]').forEach(function (input) {
    var fr = /^(\d{2})\/(\d{2})\/(\d{4})$/;
    var iso = /^(\d{4})-(\d{2})-(\d{2})$/;
    input.addEventListener('focus', function () {
      var m = fr.exec(input.value);
      var value = m ? m[3] + '-' + m[2] + '-' + m[1] : input.value;
      input.type = 'date';
      input.min = new Date().toISOString().slice(0, 10);
      input.value = iso.test(value) ? value : '';
    });
    input.addEventListener('blur', function () {
      var m = iso.exec(input.value);
      var value = m ? m[3] + '/' + m[2] + '/' + m[1] : '';
      input.type = 'text';
      input.value = value;
    });
  });
})();
