from simplejustwatchapi.justwatch import details, Offer
from pandas import read_csv, DataFrame
def get_offers(movie):
    deets = details(movie.justwatch_id, "us").offers
    print(DataFrame(deets))

    # for offer in deets.offers:


def main():
    movies = read_csv("data/to_watch.csv")
    get_offers(movies.iloc[0])
    # movies.transform(lambda x: get_offers(x), axis=1)

if __name__=="__main__":
    main()
