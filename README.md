##TODOs

### Create private repo for inputs
This repo should sit at the top-level of the advent_of_code repo.
Individual AOC inputs for each day will be organised as inputs/<year>/<day>

### Create AOC libraries
The library will be at the top-level and be named libs
Sub-directories will be created for each language, .e.g libs/rust or libs/python

### Create input scraper
Should be able to get inputs from the AOC website when run
Not sure where the AOC token would be, perhaps an environmental variable that points to a file containing the token or the token itself?
Can be put in libs

### Project organisation
Thinking of using the layout <year>/<day>/<language>, see: https://github.com/djotaku/adventofcode
