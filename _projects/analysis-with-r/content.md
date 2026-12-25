## Overview

Data Analysis with R is the third course in my Udacity Nanodegree Program. I completed this project because it is a requirement for me to graduate. R was also my first programming language and I truly love it, so this was a requirement I was happy to meet.

Udacity provided the data for this project. It contains information about bikeshare rides from Motivate, a company that runs bikeshare systems, and it covers Chicago, New York City, and Washington, DC during the first six months of 2017. Each city's file holds a sample of 300,000 rides, which gave me 900,000 rides to explore.

I built the project around the three simplest questions I could think of.

1. Which days of the week are the busiest for bike rentals in each city?
2. How does trip length compare between the different types of riders?
3. What is the gender breakdown of riders in Chicago and New York City, and does gender play a role in how long they ride?

## Analysis

I worked in a Jupyter Notebook using R. The project rubric asked for functions and loops wherever they could cut down on repeated code, so I wrote a loop to load all three city files and small functions to label and rename their columns. I didn't normally work like that in the beginning, so this requirement pushed me toward a cleaner habit.

The Washington file had no gender or birth year information. I added those columns and left them empty so that all three files would match, because guessing at the missing details could have skewed the results. I then combined everything into one dataset, calculated each rider's age, and pulled the day of the week from each start time.

That last step came with a small surprise. I ran each cell as I went along, so I spotted right away that eight start times had failed to convert. The tricky part was remembering the method that finds the differences between two columns. A quick Google search led me to R's `setdiff` function, which saved me from making things harder by inventing my own calculation. It showed me the eight problem dates, and I adjusted the conversion step so they could be read correctly.

Before answering my questions, I kept only the trips longer than 60 seconds and removed riders with a listed age of 100 or older. This took out just 187 rides and left me with 899,813.

For the busiest days, I wanted a chart that showed movement from one day to the next without needing the actual dates and times of a time series plot. A ridgeline chart gave me that sense of change across the week. I used a bar chart to compare rider types, and a box plot with a sample of 1,000 rides to compare trip length by gender.

## Results

### Busiest days of the week

![Ridgeline chart of total rides by day of the week for Chicago, New York City, and Washington](../assets/img/analysis-with-r/average_ride_on_the_busiest_day.png)

Wednesday was the busiest day overall, which surprised me. It was the peak day for both New York City and Washington, while Chicago peaked on Tuesday. New York City stood out the most, with roughly 52,000 of its sampled rides falling on a Wednesday. Saturday and Sunday had the fewest rides overall. Since each city's file held the same number of rides, these results show how riding shifts through the week within each city and not which city is busiest.

### Trip length by rider type

![Bar chart of average trip duration for dependents, subscribers, and customers](../assets/img/analysis-with-r/customers_average_more_with_trip_durations.png)

Customers took much longer rides than subscribers. The typical customer ride lasted about 23 minutes, compared to about 9 minutes for subscribers. I used the median for these numbers because a few very long trips can pull the average up. The chart shows the averages, and customers come out ahead there too. The dependent bar represents only one ride, so it can't tell us anything about that group.

I expected subscribers to ride more on weekdays and customers to take longer rides on weekends. The results support the idea that customers take longer rides, but I overlooked splitting the rider types by day, so the weekday and weekend part of my hypothesis is still untested.

### Trip length by gender

![Box plot of sampled trip duration by gender in Chicago and New York City](../assets/img/analysis-with-r/sampled_trip_duration_by_gender.png)

Men took about three times as many rides as women, with 385,065 rides compared to 124,523. Even so, women typically rode longer, at about 11 minutes compared to about 9 minutes for men. This was my other big surprise, because I didn't expect the group with fewer rides to have the longer ones. These numbers combine Chicago and New York City, since the Washington file had no gender information.

## Conclusion

This project taught me two things I will carry forward. The first is how to write custom functions to handle calculations and steps that I would otherwise repeat. The second is how to use R code in a Jupyter Notebook.

There are two things I would add if I continued this analysis. I would bring in weather data to see how rain and temperature affect the number of riders on a given day. I would also split the rider types by day, which would let me finish testing my hypothesis. To be honest, that second idea only came to me when I went back to review and reflect on my work after I had submitted the project.
