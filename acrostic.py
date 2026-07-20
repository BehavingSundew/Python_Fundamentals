peace_poem = """These things I have sPoken unto you,
         that in me yE might have peace.
   In the world ye shAll have tribulation:
      but be of good Cheer;
       I have overcomE the world."""

print(peace_poem)


#-- Using Lists and explicitly validating the vertical word.

poem_lines = [
        "These things I have sPoken unto you,",
        "         that in me yE might have peace.",
        "   In the world ye shAll have tribulation:",
        "      but be of good Cheer;",
        "       I have overcomE the world."]

acrostic_word = ""

print("--- Printing the Poem ---")

ignored_caps = {'T', 'I'}

for line in poem_lines:
    print(line)

    for character in line:
        if character.isupper() and character.isalpha() and character not in ignored_caps:
            acrostic_word += character

print("\n" + "="*30)
print(f"Extracted Vertical Word: {acrostic_word}")
print("="*30)
