#!/usr/bin/env python
# coding: utf-8

# # Zomato data analysis project

# In[1]:


import pandas as pd
import numpy as plt
import matplotlib.pyplot as plt
import seaborn as sns 


# In[2]:


dataframe = pd.read_csv(r"C:\Users\omjee\Downloads\Zomato data .csv")
print(dataframe)


# In[3]:


dataframe.head()


# In[4]:


sns.countplot(x=dataframe['listed_in(type)'])
plt.xlabel("type of restront")


# Conclusion  - majority of the restront falls in dining category

# In[5]:


grouped_data = dataframe.groupby('listed_in(type)')['votes'].sum()
result = pd.DataFrame({'votes' : grouped_data})
plt.plot(result, c= "green", marker="o")
plt.xlabel("Type of restront",c = "red" , size=20)
plt.ylabel("Votes", c="red" , size=20)


# Conclusion - dining restronts has recieved maximum votes

# In[6]:


dataframe.head()


# In[7]:


plt.hist(dataframe['rate'],bins =8)
plt.title("ratings distribution")
plt.show()


# conclusion - majority restronts recived ratings from 4.1 to 4.5

# Average order seending by couples

# In[8]:


couple_data= dataframe['approx_cost(for two people)']
sns.countplot(x=couple_data)


# conclusion - the majority of the couples resturants with an approx cost of 300 rupees

# In[9]:


# which mode recieve maximum rating


# In[10]:


dataframe.head()


# In[11]:


plt.figure(figsize = (3,6))
sns.boxplot(x = 'votes', y = 'rate', data = dataframe)


# conclusion - offline order recieved lower rating in comparison to online order

# In[18]:


pivot_table = dataframe.pivot_table(index='listed_in(type)', columns='online_order', aggfunc='size', fill_value=0)
sns.heatmap(pivot_table, annot=True, cmap="YlGnBu", fmt='d')
plt.title("Heatmap")
plt.xlabel("Online Order")
plt.ylabel("Listed In (Type)")
plt.show()


# CONCLUSION : Dining restaurans primarily accept offline orders, whereas cafes primarily recieve online orders. This suggests that clints prefer orders in person at restronts, but prefer online ordering at cafes.
