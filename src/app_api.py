import requests

def get_movie_info_by_id(movie_id):
    url = f'https://moviesapi.ir/api/v1/movies/{movie_id}'
    response = requests.get(url)

    if response.status_code != 200 :
        return "Error"
    else:
        response = response.json()
        movie = response['title']
        year = response['year']
        country = response['country']
        imdb = response['imdb_rating']


        return movie, year, country, imdb

'''if __name__ == '__main__':
    movie_id = input('Enter movie id: ')
    result = get_movie_info_by_id(movie_id)
    print(f'result = {result}')'''

def get_movie_info_by_name(movie_name, page=1):
    url = f'https://moviesapi.ir/api/v1/movies'

    my_params = {
        'q' : movie_name ,
        'page' : page  
    }

    response = requests.get(url, params= my_params)

    if response.status_code != 200 :
            return "Error"
    else:
        response = response.json()
        response = response['data'][0]
        movie = response['title']
        year = response['year']
        country = response['country']
        imdb = response['imdb_rating']

        return movie, year, country, imdb

'''if __name__ == '__main__':
    movie_name = input('Enter movie name: ')
    result = get_movie_info_by_name(movie_name)
    print(f'result = {result}')
'''

def get_movie_lists(page=1):
    url = f'https://moviesapi.ir/api/v1/movies'

    movie_data = []

    my_params = {
        'page' : page  
    }

    response = requests.get(url, params= my_params)

    if response.status_code != 200 :
            return "Error"
    else:
        response = response.json()

        for i in range(10):
            data = response['data'][i]
            title = data['title']
            year = data['year']
            country = data['country']
            imdb_rate = data['imdb_rating']
            mydict = {"title" : title, "year" : year, "country" : country ,"imdb_rate" : imdb_rate}
            #print(f'title = {title}\nyear = {year}\ncountry = {country}\nimdb_rate = {imdb_rate}\n')
            #print('-' * 30)
            movie_data.append(mydict)
            
    return movie_data

if __name__ == '__main__':
    page = input('Enter page: ')
    get_movie_lists(page)

