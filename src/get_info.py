from simplejustwatchapi.justwatch import (
    search,
)
from pandas import read_csv, DataFrame, merge

"""returns Offer https://electronic-mango.github.io/simple-justwatch-python-api/API%20Reference/data/#simplejustwatchapi.tuples.Offer
important fields:
monetization_type ["BUY" | "RENT" | "FLATRATE"]
price_value: Current price
type: ??
package [OfferPackage]: platform info; see technical_name, short_name, and monetization_types
available_to: when offer ends
"""

def get_movie_info(movie):
    if movie['runtime'] != movie['runtime']:
        result = search(
            f"{movie['Name']} {movie['Year']}", country="US", language="en", count=1
        )[0]
        movie["imdb_id"] = result.imdb_id
        movie["justwatch_id"] = result.entry_id
        movie["runtime"] = result.runtime_minutes
    return movie


dump = read_csv("data/watchlist-roboraptor3000.csv")
dump["owned"] = False
try:
    to_watch = read_csv("data/movie_list.csv")
except FileNotFoundError:
    to_watch = DataFrame(
        columns=["Name", "Year", "justwatch_id", "imdb_id", "runtime", "owned"]
    )
    to_watch["owned"] = False

to_watch = merge(dump, to_watch, how="outer")
test = to_watch.transform(lambda x: get_movie_info(x), axis=1)
with open("data/to_watch.csv", "w") as f:
    test.to_csv(f, index=False)
