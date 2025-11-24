🎓 Project Report: AI Sentiment Analysis Tool

1. Problem Statement

These days, people post a lot of things on the internet—like reviews, comments, and tweets. It is impossible for a human to read all of them manually to understand if people are happy or angry. We need a computer program that can automatically read text and tell us the "sentiment" (emotion) behind it.

2. Proposed Solution

I have developed a Sentiment Analysis Tool using Python. This program takes a sentence as input and uses basic Natural Language Processing (NLP) to decide if the sentence is Positive, Negative, or Neutral. It also saves the data so users can look at their past analysis.

3. Objectives

The main goals of my project were:

To learn how to use Python for real-world tasks.

To understand how basic AI/NLP works (using TextBlob).

To learn how to save and load data using JSON files (File Handling).

To build a working Command Line Interface (CLI) menu.

To implement basic operations like Adding, Viewing, and Deleting data (CRUD).

4. Scope

This is a desktop console application.

Input: You can type a sentence or load a text file.

Processing: It calculates a "Polarity Score" (from -1 to +1).

Output: It tells you the mood (e.g., "Positive") and the score.

Storage: Data is kept in a local file on your computer.

5. How it Works (Methodology)

I used a modular approach to write the code:

User Input: The program asks the user to select an option from a menu.

The "Brain": I used a library called TextBlob. It looks at the words in the sentence. If the words are mostly good (like "happy", "great"), it gives a positive score. If they are bad (like "sad", "terrible"), it gives a negative score.

Database: I created a simple class to handle saving and reading from a .json file.

6. Tools Used

Python: The main programming language.

TextBlob: A library that makes NLP easy.

JSON: For storing the records permanently.

VS Code / Notepad: Used for writing the code.

7. Conclusion

By doing this project, I learned a lot about how Python handles files and how we can use libraries to do complex tasks like analyzing human language. It is a simple step into the world of AI.