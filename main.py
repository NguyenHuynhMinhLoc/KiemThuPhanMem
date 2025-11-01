def classify_number(x):
    if (x > 0):
        if ( x % 2 ) == 0:
            return "Positive Even"
        else:
            return "Positive Odd"
    elif ( x < 0 ):
        return "Negative"
    else:
        return "Zero"