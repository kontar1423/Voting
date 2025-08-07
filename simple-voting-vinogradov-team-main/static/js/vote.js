   
let hasVoted = false;
const form = document.getElementById('voting-form');
const voteButton = document.getElementById('vote-button');
const errorMessage = document.getElementById('error-message');
const successMessage = document.getElementById('success-message');

form.addEventListener('submit', function(event) {
    event.preventDefault(); 

    if (hasVoted) {
        errorMessage.style.display = 'block';
        successMessage.style.display = 'none';
    } else {
        hasVoted = true;
        errorMessage.style.display = 'none';
        successMessage.style.display = 'block';
        voteButton.disabled = true; 
    }
});