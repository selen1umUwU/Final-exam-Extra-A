
# Extra-A: Python Gradebook CLI  
Author: Hoàng Minh Thống  
Date: 2025  

## Overview
This project is a simple Gradebook application built with Python.  
It allows users to add course information, view the full course list, and calculate GPA based on course scores and credits.  
All data is saved into a JSON file so the information remains available between program runs.

## Features
- Add new courses with:
  - Course code  
  - Course name  
  - Credits  
  - Semester  
  - Score  
- View all saved courses  
- GPA calculation using grade points  
- Automatic JSON file storage  
- Simple text-based menu interface  

## How It Works
When the program starts:
1. It loads data from `gradebook.json`.  
2. The main menu appears with four options:
   - Add course  
   - Show courses  
   - Compute GPA  
   - Exit  

Courses are stored in a list of dictionaries, and GPA is calculated using the formula:

