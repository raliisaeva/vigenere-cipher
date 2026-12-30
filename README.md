# Vignère Cipher
## Project Overview
* This program was created to explore encryption techniques. It allows the user to encrypt and decrypt secret messages using the Vignère cipher. The code is interactive.
* The project was created for the Cryptography course from the Cybersecurity track in the **Girls Who Code** program.

## Historical Background
* The Vigenère cipher was developed in the 16th century by the French cryptologist Blaise de Vigenère. It is based on the famous Caesar cipher, but with changing alphabets.
* For a long time, this cipher was regarded as unbreakable. Finally, Friedrich Wilhelm Kasiski published a method to decode a text that was encoded with a Vigenère cipher in the 19th century.

## How Does the Cipher Work?
* A key of arbitrary length has to be chosen. The key, and the text that will be encoded, have to use characters from the same alphabet.
* Next up are the following steps used for encoding:
  1. We write the key beneath the plaintext and repeat it until the whole length of the plaintext is covered. For easier, in the next steps we'll be referring to this as the 'keytext.'
  2. We get the current symbol of the 'keytext' and check its position in our list of possible characters.
  3. Then we use the Caeser's Cipher to encode the character from our plaintext with the key being the number referring to that position.
  4. We continue that to encode the whole message, every time changing the current key used for the Caeser's Cipher according to the current symbol of the 'keytext.'

## Resource
* You can find out more about the cipher on: https://www.cryptool.org/en/cto/vigenere/
* There you can also generate input and output for the program! Just copy and paste that link into your browser.
