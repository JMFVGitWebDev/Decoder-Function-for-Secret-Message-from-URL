#Make sure the right import statement is placed here up at the top, as a Pandas DataFrame will be used to initially scrape the data from the URL.
import pandas as pd

#Define the function, including "url" as a parameter which will point to the data needed to decode the message.
def decode_secret_message(url):
    #The pandas "read_html" function is fed the "url" parameter here to return the data taken from the URL that is needed for the message.
    tables = pd.read_html(
        url,
        encoding='utf-8')

    #Create the DataFrame, using the data that the "read_html" function returns above.
    df = tables[0]

    #Convert the DataFrame into a list of lists, as the unnecessary column header names included in the data scraped from the URL can be easily isolated their own list and then removed.
    raw_list = df.values.tolist()

    #Slice off the very first list (the column header names) in the new list of lists.
    raw_list = raw_list[1:]

    #The X and Y coordinate values, which are up until this point string values inside the list of lists, needed to be converted to integers for eventual ordering amongst the lists.
    #This ordering needs to take place because, in order for the message to be decoded properly, the characters with the greatest Y coordinate values, and within those groupings of the greatest Y coordinate values those with the smallest X coordinate values, must be printed first.
    #However, because the character itself inside each list is not and can never be an integer, the "to_number" function below is needed to skip over such character values in each list when it comes to integer conversion.

    def to_number(val): #Function takes each value in each list as a parameter.
        try:
            return int(val) #The function first tries to convert the value into an integer.
        except ValueError:
                return val  #But if the value cannot be turned into an integer (AKA the character value inside each list), the value of the item is kept as is.

    #Create a new list of lists by calling the "to_number" function above for each item in each list.
    clean_data = [[to_number(x) for x in row] for row in raw_list]

    #Perform the list organization on this new list of lists that was mentioned above: first order the lists by Y coordinate value descending (AKA '-x[2]'), but then order lists with the same Y coordinate values by X coordinate value ascending (AKA 'x[0]').
    clean_data.sort(key=lambda x: (-x[2], x[0]))

    #A set is also needed to uniquely identify each Y coordinate value in the data. These distinct values will serve as the outer loop iterations below, as the Y coordinate values for each list can be compared to them to make sure the Y coordinate descending order for printing each character in the proper order is maintained.
    unique_YCoordinate_items = {int(x) for x in df[2].iloc[1:]} #The set grabs Y coordinate values (AKA "df[2]" because it is the third column in the data) from the original DataFrame, making sure to exclude the first row value using "iloc[1:]" because it is the column header name in the DataFrame.
    unique_YCoordinate_items_sorted = sorted(list(unique_YCoordinate_items), reverse=True) #The set's values are ordered in descending order to match the list of lists order so that the characters are ultimately printed in Y coordinate descending fashion.

    #A string is created to serve as what will be added to and ultimately printed as a horizontal collection of characters for each Y coordinate grouping.
    string = ""

    for item in unique_YCoordinate_items_sorted: #As stated above, the set will be used for the sake of the outer loop.
        for j in range(len(clean_data)): #The inner loop iterates through each list in the list of lists.
            if clean_data[j][2] == item: #Test if the Y coordinate value of the jth list (AKA "[j][2]") matches the current outer loop Y coordinate iteration.
                if clean_data[j][0] - clean_data[j - 1][0] > 1: #Account for spaces that are meant to be in place between characters by determining if there is a difference of 2 or more between successive X coordinate values within the same Y coordinate grouping.
                    string += " " * ((clean_data[j][0] - clean_data[j - 1][0]) - 1) #Add to the string the number of spaces that exist between two successive X coordinate values.
                string += clean_data[j][1] #Add to the string the character value of the list in question (AKA "clean_data[j][1]").
        print(string) #Finally, print the string with all character values, and spaces if necessary, accounted for the given Y coordinate level.
        string = "" #Empty the string before the next iteration of the outer loop begins because a new Y coordinate value means a new line is starting and the information from the previous level is no longer needed.

#Call the decoder function with a specific URL value to decode the message.
decode_secret_message("https://docs.google.com/document/u/0/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub")
