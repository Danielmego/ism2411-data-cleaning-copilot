# Reflection on Data Cleaning Project

**Name:** Daniel Mendez  
**Date:** 2025-12-06  

## What Copilot Generated

I used GitHub Copilot to help write several functions in my Python script.  
For example, I prompted Copilot with comments like `# remove invalid rows` or `# handle missing values`, and it suggested code for `remove_invalid()` and `handle_missing()`.  
Copilot generated a basic structure for cleaning the data and converting text to numbers.

## What I Modified

I modified Copilot’s suggestions to match my project needs.  
For example:
- I renamed variables to be more descriptive (`df` for DataFrame, `raw` and `clean` for file paths)  
- I added steps to clean product names and categories (`clean_text()`)  
- I ensured missing values were filled consistently with the median instead of being left as NaN  

## What I Learned

I learned how to clean messy sales data using Python and Pandas.  
I learned that Copilot is helpful for generating code templates, but it often needs adjustments to fit your data and logic.  
For example, I had to carefully handle negative quantities and spaces in product names, which Copilot did not fully account for.  
Overall, I now understand a full data-cleaning workflow: loading raw data, cleaning it, handling missing or invalid values, and saving a clean CSV.
