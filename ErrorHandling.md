# ErrorHandling

## Try-trap block

```
attempt:
    x = 10 / 0
trap Blame as e:
    output("Error: |e|")
```

