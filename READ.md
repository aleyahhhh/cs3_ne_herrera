SG7 – Class Relationships
Class / Method: CommutePlanner, Route
How it is used: The route class contains a list of Route objects. Each Route object also contains a Transport object. This demonstrates relationships between classes.

SG8 – Encapsulation
Class / Method: Route
How it is used: The Route class protects its important attributes using double underscores. Getter methods are provided to access the terminal, transport, and number of rides.

SG9 – Inheritance
Class / Method: Jeepney, ModernJeepney, Bus
How it is used: These three classes inherit from the Transport parent class. They reuse its initialization method through super().__init__().

SG10 – Method Overriding
Class / Method: calculate_fare()
How it is used: The Jeepney, ModernJeepney, and Bus classes override the calculate_fare() method to return their own transportation fares.

SG11 – Polymorphism
Class / Method: Route.calculate_one_way()
How it is used: The method calls calculate_fare() without needing to know the specific transportation type. Each subclass provides a different fare.

SG12 – Abstraction
Class / Method: Transport 
How it is used: The Transport class uses Python's ABC module and defines calculate_fare() as an abstract method. Its subclasses implement the method with their own fare values.

