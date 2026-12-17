"""Compare TMDB records dropped vs. kept at the 'budget and revenue > 0' step.
Usage: python dropped_vs_kept.py ../data/movies_raw_1.csv
"""
import sys
import pandas as pd

d = pd.read_csv(sys.argv[1]).drop_duplicates("movie_id")
d["year"] = pd.to_datetime(d.release_date, errors="coerce").dt.year
kept = (d.budget > 0) & (d.revenue > 0)
d["us"] = d.production_countries.fillna("").str.contains("United States")
d["english"] = d.original_language.eq("en")
d["first_genre"] = d.genres.fillna("Unknown").str.split("|").str[0]
g = d.groupby(kept)
out = pd.DataFrame({
    "n": g.size(),
    "pct_US": g.us.mean() * 100,
    "pct_English": g.english.mean() * 100,
    "median_runtime": g.runtime.median(),
    "median_year": g.year.median(),
    "median_vote_count": g.vote_count.median(),
    "median_popularity": g.popularity.median(),
}).round(1)
print(out.rename(index={False: "dropped", True: "kept"}))
print(pd.crosstab(d.first_genre, kept, normalize="columns").mul(100).round(1)
      .rename(columns={False: "dropped", True: "kept"}).sort_values("kept", ascending=False).head(9))
