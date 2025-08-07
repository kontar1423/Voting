let count = 1;
document.addEventListener('DOMContentLoaded', function() {
    const addOptionButton = document.getElementById('addOption');
    const optionsContainer = document.getElementById('optionsContainer');
    
    addOptionButton.addEventListener('click', function() {
        if(count < 4){
            count++;
            
            const newLabel = document.createElement('label');
            newLabel.setAttribute('for', `option${count}`);
            newLabel.textContent = `Вариант ${count}:`;
            
            const newInput = document.createElement('input');
            newInput.type = 'text';
            newInput.id = `option${count}`;
            newInput.name = 'options[]';
            newInput.required = true;
            
            optionsContainer.appendChild(newLabel);
            optionsContainer.appendChild(newInput);
        }
        else{
            addOptionButton.disabled = true;
            alert("Maximum 4 options allowed");
        }

        if(count >= 2){
            document.getElementById('createVoteButton').disabled = false;
        }
    });
});