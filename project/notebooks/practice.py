#!/usr/bin/env python
# coding: utf-8

# # Python performance comparison
# 
# ## List comprehension vs for loop
# 
# This notebook compares the execution time of two methods.

# In[1]:


numbers=list(range(10000))
print(numbers[:10])


# In[2]:


get_ipython().run_line_magic('timeit', '[x*2 for x in numbers]')


# In[3]:


get_ipython().run_cell_magic('timeit', '', 'result=[]\nfor x in numbers:\n    result.append(x*2)\n')


# # Conclusion
# 
# 1. List comprehension is concise and easy to write.
# 2. For loops are useful for complex operations.
# 3. %timeit measures code execution time.
# 4. List comprehension was faster in this experiment.

# ## When to use Notebook and python file
# 
# 1. jupyter Notebook is useful for data analysis and experiments.
# 2. it allows us to execute code cell by cell.
# 3. python files are useful for developing applications and reusable programs.
# 4. python files are easier to maintain and deploy in larger projects.

# 
