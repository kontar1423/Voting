const password = document.getElementById('password');
const confirmPassword = document.getElementById('reqpassword');
const signupButton = document.getElementById('signupbut');
const errorMessage = document.getElementById('error-message');

function validatePasswords() {
    if (password.value === confirmPassword.value && password.value !== '') {
        signupButton.disabled = false;
        errorMessage.style.display = 'none';
    } else {
        signupButton.disabled = true;
        errorMessage.style.display = 'block';
    }
}

password.addEventListener('input', validatePasswords);
confirmPassword.addEventListener('input', validatePasswords);