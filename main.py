import csv
import Counter

def actor_movie_counts(last_watched_file, actors_file):
    watched_movies = [] #go through last watched file first

    #count how many times each movie was watched
    movie_watch_ccounts = Counter(watched_movies)

    #count actor appears
    actor_counts = Counter()

    #add watch count to actor's total if the movie was watched
    if movie in movie_watch_counts:
        actor_counts[actor] += movie_watch_counts[movie]

    for actor, count in actor_counts.items(): #print actors who appears more than once
        if count > 1:
            print(f"{actor}: {counter}")
