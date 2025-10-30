import string
import array as arr

# Global variables
initialPosition = 0
shiftedPosition = 0
shiftedMessage = ""
lettersLower = string.ascii_lowercase
lettersUpper = string.ascii_uppercase
numbers = string.digits
#symbols = string.punctuation
possibleCharacters = lettersUpper + lettersLower + numbers
continueTesting = "yes"

# Define the function called encryptOrDecrypt
def encryptOrDecrypt():
  global shiftedPosition
  if mode.lower() == "encrypt":
    shiftedPosition = initialPosition + key
  elif mode.lower() == "decrypt":
    shiftedPosition = initialPosition - key

# Define the function called wraparound
def wraparound():
  global shiftedPosition
  if shiftedPosition >= len(possibleCharacters):
    shiftedPosition = shiftedPosition - len(possibleCharacters)
  elif shiftedPosition < 0:
    shiftedPosition = shiftedPosition + len(possibleCharacters)

# Run code

# Introduction
print("Welcome! This program will encrypt or decrypt your secret message using the Vigenère cipher.")
print("Before we begin, here's a brief explanation on the cipher, to understand better how the program works.")
input("\nPress enter to see how it was created and the way it works.")
print("\n -> Historical Background\nThe Vigenère cipher was developed in the 16th century by the French cryptologist Blaise de Vigenère. It is based on the Caesar cipher, but with changing alphabets. For long time this cipher was regarded as unbreakable. Finally, Friedrich Wilhelm Kasiski published a method to decode a text that was encoded with a Vigenère cipher in the 19th century.\n\n -> How does the cipher work?\nA key of arbitrary length has to be chosen. The key, and the text that will be encoded, have to use characters from the same alphabet.Next up are the following steps used for encoding:\n  1. We write the key beneath the plaintext and repeat it until the whole length of the plaintext is covered. For easier, in the next steps we'll be referring to this as the 'keytext.'\n  2. We get the current symbol of the 'keytext' and check its position in our list of possible characters.\n  3. Then we use the Caeser's Cipher to encode the character from our plaintext with the key being the number referring to that position.\n  4. We continue that to encode the whole message, every time changing the current key used for the Caesr's Cipher according to the current symbol of the 'keytext.'\n\n -> Resource\nYou can find out more about the cipher on:\nhttps://www.cryptool.org/en/cto/vigenere/\nThere you can also generate input and output for the program! Just copy and paste that link into your browser.")
input("\n\nAre you ready to continue and try out the cipher yourself? Press enter!")
print("\nWhen creating your message, you may only choose from the following characters: " + possibleCharacters + "\n\nLet's get started!\n")

while continueTesting == "yes":
  # Receive user input
  initialMessage = input("What is your message? ")
  print("!!! Disclaimer: If in your message you have used any characters that are not from the list above, they would be printed as they are. Only the allowed characters will be included in the 'counting' in the keytext as well.")
  
  key = input("\nWhat is the key? Write a sequence of characters only using the ones from above. ")
  keyReadable = False
  while keyReadable == False:
    keyReadable = True
    for character in key:
      if (character in possibleCharacters) == False:
        key = input("\nI'm sorry, but in your key you have used a character that's not in the allowed characters. Please enter a key that uses symbols only from the allowed ones. ")
        keyReadable = False
        break
  
  mode = input("\nDo you want to encrypt or decrypt? ")
  while mode.lower() != "encrypt" and mode.lower() != "decrypt":
    mode = input("\nI'm sorry, but you have typed an option different from the possible ones. Please enter your preference again. ")
  
  # Doing the keytext but directly accessing the numbers regarding the characters' positions in the list
  keyMessage = arr.array('i', [])
  currentKeyPosition = 0
  for character in initialMessage:
    if character in possibleCharacters:
      keyMessage.append(possibleCharacters.find(key[currentKeyPosition]))
      currentKeyPosition = currentKeyPosition + 1
      if currentKeyPosition == len(key):
        currentKeyPosition = 0
    else:
      keyMessage.append(-1)
  
  # Encrypt or decrypt the message
  currentIndex = 0
  for character in initialMessage:
    if character in possibleCharacters:
      initialPosition = possibleCharacters.find(character)
      key = keyMessage[currentIndex]
      encryptOrDecrypt()
      wraparound()
      shiftedMessage = shiftedMessage + possibleCharacters[shiftedPosition]
    else:
      shiftedMessage = shiftedMessage + character
    currentIndex = currentIndex + 1
  
  # Print the shifted message
  print("\n~~~~~~~~")
  print("\nYour " + mode.lower() + "ed message is: " + shiftedMessage)
  print("\n~~~~~~~~")
  continueTesting = input("Do you want to try that again? Enter either 'yes' or 'no.' ")
  while continueTesting != "yes" and continueTesting != "no":
    continueTesting = input("I didn't catch that. Please type in 'yes' or 'no.' ")

input("\n\nPress enter to see a comparison of the Caesar's Cipher and the Vigenère Cipher.")
print("In conclusion, the Vignère Cipher is way more complex to crack, it took people 3 centuries to crack it manually! Though now, with computers, it's not as hard and the algorithm is still pretty easy to understand.\n\nThe key length can be the same, especially since the Vignère Cipher is based on the Caesar's one and even includes the latter in its own structure. In this program we're just using a combination of uppercase and lowecase letters and numbers since that way we can test if our program works correclty in the website.\n\nIt's also important to note that the security depends based on the length of the key. The first step is to find that out, after is just brute force until finding the pattern, identicallt to the Caesar's Cipher cracking.")
print("\nThank you for looking at my project!")