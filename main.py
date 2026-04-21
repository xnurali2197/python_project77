class Observer:
    def update(self, data):
        pass

class Subject:
    def __init__(self):
        self.observers = []

    def attach(self, observer):
        self.observers.append(observer)

    def detach(self, observer):
        self.observers.remove(observer)

    def notify(self, data):
        for observer in self.observers:
            observer.update(data)

class ConcreteSubject(Subject):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.data = None

    def set_data(self, data):
        self.data = data
        self.notify(data)

class ConcreteObserver(Observer):
    def __init__(self, name):
        self.name = name

    def update(self, data):
        print(f"{self.name} received update: {data}")

class WeatherStation(ConcreteSubject):
    def __init__(self):
        super().__init__("Weather Station")

class NewsChannel(ConcreteObserver):
    def __init__(self):
        super().__init__("News Channel")

class WeatherApp(ConcreteObserver):
    def __init__(self):
        super().__init__("Weather App")

weather_station = WeatherStation()
news_channel = NewsChannel()
weather_app = WeatherApp()

weather_station.attach(news_channel)
weather_station.attach(weather_app)

weather_station.set_data("Sunny")
weather_station.set_data("Rainy")

weather_station.detach(news_channel)

weather_station.set_data("Windy")