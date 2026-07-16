from simplejustwatchapi.justwatch import details
from pandas import read_csv
def get_offers(movie):
    deets = details(movie.justwatch_id, "us").offers
    movie["offers"] = [result for result in deets]
    return movie

def main():
    movies = read_csv("data/output.csv")
    movies["offers"] = None
    m = movies.transform(lambda x: get_offers(x), axis=1)
    print(m.explode("offers").iloc[0]["offers"])

if __name__=="__main__":
    main()
