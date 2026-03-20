import requests
import json

def get_player_data(player_id):
    url = f"https://api.clashroyale.com/v1/players/%23{player_id}"
    headers = {"Authorization": "Bearer YOUR_API_KEY"}
    response = requests.get(url, headers=headers)
    return response.json()


def main():
    player_id = input("Enter your player ID: ").replace('#', '')
    data = get_player_data(player_id)
    print(f"Player Name: {data['name']}")
    print(f"Trophies: {data['trophies']}")

    play_style = input("Describe your playing style (Aggressive, Defensive, Balanced): ")
    if play_style.lower() == 'aggressive':
        recommendations = ['Giant', 'Hog Rider', 'Battle Ram']
    elif play_style.lower() == 'defensive':
        recommendations = ['Tornado', 'Inferno Tower', 'P.E.K.K.A']
    else:
        recommendations = ['Knight', 'Electro Wizard', 'Fireball']

    print(f"Recommended decks for {play_style} style: {recommendations}")

if __name__ == "__main__":
    main()