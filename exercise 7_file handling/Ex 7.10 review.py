'''Write a Python program to read the file line by line and classify each review as Positive, Negative, 
or Neutral. Count positive and negative keywords without considering case. Classify a review as 
Positive when the positive count is greater, Negative when the negative count is greater, and 
Neutral when the counts are equal. Display each review with its classification, count the number of 
reviews in each category, and write the results to sentiment_report.txt.'''

def analyze_reviews():
    f = open("reviews.txt", "r")
    content = f.readlines()
    f.close()
    pos_keywords = {"excellent", "good", "great", "fast", "easy", "happy"}
    neg_keywords = {"bad", "poor", "slow", "expensive", "disappointing", "worst"}
    pos=0
    neg=0
    neu=0
    for i in content:
        p=0
        n=0
        words=i.split()
        for j in words:
            if j.lower() in pos_keywords:
                p+=1
            if j.lower() in neg_keywords:
                n+=1
        if p>n:
            pos+=1
        if p<n:
            neg+=1
        if p==n:
            neu+=1
        
    f2=open("sentiment_report.txt", "w")
    summary = (
        f"\n----------------------------------------\n"
        f"SUMMARY STATISTICS:\n"
        f"• Total Positive Reviews: {pos}\n"
        f"• Total Negative Reviews: {neg}\n"
        f"• Total Neutral Reviews: {neu}\n"
    )
    f2.write(summary)
    f2.close()
    print("Report successfully written to 'sentiment_report.txt'.")

analyze_reviews()
