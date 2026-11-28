const maxFrogCapacity = 15;

let numFrogs = prompt("how many frogs are about to jump in?");

const isPondOverCapacity = numFrogs >= maxFrogCapacity;

const messageToPrint = isPondOverCapacity ? "it's too crowded!" : "come on in!";

print(messageToPrint);