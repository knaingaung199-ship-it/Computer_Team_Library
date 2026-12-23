function selectGender(value, label) {
    const select = document.getElementById('id_gender');
    const text = document.getElementById('genderText');
    const menu = document.getElementById('genderMenu');

    select.value = value;

    text.innerText = label;

    text.classList.remove('text-gray-400');
    text.classList.add('text-gray-600');

    menu.classList.add('hidden');
}