# Classes

## Basic blueprint with constructor

```
blueprint Person:
    spec prep(own, name):
        own.name = name
    spec greet(own):
        output("Hi, I am |own.name|!")

p = Person("Aadi")
p.greet()
```

