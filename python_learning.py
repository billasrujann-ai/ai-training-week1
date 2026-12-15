#!/usr/bin/env python
# coding: utf-8

# In[1]:


print("Hello World")


# In[ ]:


## Performance Comparison: List Comprehension vs For Loop


# %timeit [x * 2 for x in range(10000)]

# %%timeit
# result = []
# for x in range(10000):
#     result.append(x * 2)

# notes = """
# 1. Use a Jupyter Notebook (.ipynb) for exploratory data analysis (EDA), charts, and step-by-step experimentation.
# 2. Notebooks let you view outputs, tables, and graphs inline right below each cell.
# 3. Use a .py script for production pipelines, reusable functions, and automated scheduled jobs.
# 4. .py files are cleaner for version control diffs and easy to import or run from the terminal.
# """
# print(notes)
