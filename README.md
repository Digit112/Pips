# Pips

Pips is a great game served by the NY Times, in which you are presented with a map of tiles on which you can place dominoes. Various regions of the grid are blocked off with a constraint on the pips which can appear there.

### Terminology

We refer to one side, or half, of a domino as an "omino". Ominos of values 0-6 are called "naughts", "singles", "doubles", "triples", "quadruples", "pentets", and "sextets". This makes it easy to talk about how many of an omino we have, e.g. "I have three triples".

A "tile" is a square on which an omino may be placed. A "group" is a connected set of tiles with a constraint. The set of tiles and groups is called the "map".

## Strategies

In my experience, Pips is a game that causes a lot of guessing. A part of the game's skill is knowing when to guess, what guess will give you the most information, and keeping track of what you've already tried. However, without any strategies to use, the puzzles would certainly be far more tedious than they are!

So, here are some basic Pips solving techniques.

### Blockout

It is often possible to know definitively that a pair of tiles will be occupied by a single domino even before you know which domino it will be. Any tile that has exactly one neighbor, for example, will appear as a kind of peninsula. That tile and its neighbor will be occuped by one domino.

```
    ##::##
    ::  ::
##::##::##
        ::
        ##
```

Here, the tiles are denoted by `##` and the connections between them by `::`. To denote a blockout, we replace the colons with `--` or `||` (to show a domino must span these two tiles) or with blank spaces (to show a domino must *not* span these two tiles.)

We have two peninsulas, the left-most and bottom-most tiles, so dominos *must* connect those tiles to their neighbors.

```
    ##::##
          
##--##  ##
        ||
        ##
```

The other potential connections have vanished. The top tiles now have only each other for neighbors which have not already been blocked out, so we have fully been able to blockout this map.

```
    ##--##
          
##--##  ##
        ||
        ##
```

Sometimes we don't know the blockout for sure, but we know only a small number of blockouts exist.

```
    ##::##
    ::  ::
##::##::##
::  ::  ::
##::##::##
```

This grid has 10 connections and therefore - in some sense - 2^10 or 1024 possible configurations for which connections are spanned or not spanned.

However, only four of those are valid. They are:

```
    ##  ##          ##--##          ##--##          ##--##
    ||  ||                                                
##  ##  ##      ##  ##  ##      ##  ##--##      ##--##  ##
||              ||  ||  ||      ||                      ||
##  ##--##      ##  ##  ##      ##  ##--##      ##--##  ##
```

This is modeled by my program as a blockout tree - a hierarchy where each node represents a guess about the true blockout of a map. The number of leaf nodes gives the true number of blockouts on that map.

**An effective Pips strategy is to enumerate the possible blockouts and attempt to solve with each of them in turn. Typically, it will become clear very quickly if your choice of blockout was wrong.**

Here's another interesting case with 11 connections and 4 possible blockouts, where one domino in the middle happens to be the same in all of them:

```
##::##  ##--##  ##::##
::  ::          ::  ::
##::##          ##::##
```

Adding a four-tile channel to the bottom adds only a single possible blockout:

```
Previous Option:                      New Blockout:
Still four possible sub-blockouts     Only Option
##::##  ##--##  ##::##                ##  ##--##  ##--##  ##
::  ::          ::  ::                ||                  ||
##::##          ##::##                ##  ##          ##  ##
                                          ||          ||    
    ##--##  ##--##                        ##  ##--##  ##    
```

### Triviality

A blockout is called trivial if it can be completed without knowledge of the dominoes and groups on the map. Any one-tile-wide path which does not loop on itself is trivial.
```
##::##          ##::##
    ::          ::
    ##::##::##::##

##--##          ##--##
                  
    ##--##  ##--##
```

The simplest nontrivial blockout is the 2 by 2 square, which has two configurations.

```
##::##
::  ::
##::##

##--##  OR  ##  ##
            ||  ||
##--##      ##  ##
```

## Groups and Constraints

The next step is to constrain the list of candidates on each tile.

An "omino" is a half of a domino. We're basically ignoring that the ominos are always paired for the purposes of this strategy, to make it simpler.

A condition is shown with two characters, expanding the ASCII representation of a tile to three characters since the left is reserved for the value of the omino on this tile.

Here are the possible conditions:

```
== !=
=0 =1 =2 =3 =4 =5 =6 =7 =8 =9 10 11 12 ... 99
>0 >1 >2 >3 >4 >5 >6 >7 >8 >9 >a >b >c ... >z
      <2 <3 <4 <5 <6 <7 <8 <9 <a <b <c ... <z
```

`<1` is omitted since it is equivalent to `=0`. If an equality condition specifies a two-digit number, the equals sign is omitted. For the other conditions which can specify large numbers, We start using letters, with a, b, c for 10, 11, 12 up to x, y, z for 33, 34, 35.

For example, here is a 4-tile puzzle with three groups, each occupying a single tile.

```
With Groups:    Without Groups:
#=1:#=1         ##::##
    ::              ::
    ##::#>2         ##::##
```

Here again, with the blockout completed:

```
With Groups:    Without Groups:
#=1-#=1         ##--##    
                           
    ##--#>2         ##--##
```

Note that the two upper tiles are not in the same group just because they happen to have the same condition. Instead, the symbols for a connection between tiles are modified if those tiles are in the same group.

- `||` becomes `[]`
- `  ` becomes `''`
- `-` and `--` become `~` and `~~`
- `:` and `::` become `;` and `;;`

Here's the same map as above but with the two `=1` groups merged into a single group:

```
##;;#=1    
    ::     
    ##::#>2
```

Note that it is not necessary to put the `=1` on both tiles, since we know the condition is the same for both - they both belong to the same group. There is no rule for which tile should have the condition on it, I try to put it on a tile with no neighbor to its right.

Here again, with the blockout:

```
##~~#=1    
           
    ##--#>2
```

The same as above, rotated 90 degrees counter-clockwise:

```
    #>2
    ||
##  ##
[]
#=1
```

### Solutions

In addition to a completed blockout, a solution is denoted by placing the number of the omino in the left `#` representing a tile. So `##` becomes, for example, `2#`, and `#!=` might become `5!=`

Here is the 100th NYT pips game with incomplete blockout:

```
#>2     ##::##::#==     ##::##;;#=0
||      ;;      ;;      ;;      ::
##      #10     ##      #17     ##
''      ::      ;;      ;;      ;;
#10     #=0     ##      ##      #=5
||      ;;      ::      ;;      ::
##      ##;;##::##      ##::##;;#12

Dominos:
54 00 52 11 42 55 62 04 12 60 30 63
```

Here it is with the solution and correct blockout:

```
4>2     4#~~2#  1==     4#--0#''0=0
||      ''      []      ''      ||
5#      610     1#      517     3#
''      ||      ''      []      ''
510     0=0     1#      5#      2=5
||      ''      ||      ''      ||
2#      0#~~0#  2#      3#--6#''612
```

And here are the same things, as they appear on the NYT website:

![image](images/blank.png)
![image](images/solved.png)

## Tile Candidacy Reduction

### Omino Respect

Removes ominos as candidates from all tiles if all ominos of that type are reserved or if we have none in the first place.

### Constraint Respect

Removes candidates which wholly invalidate a group. Don't place a sextet (omino of value 6) in an `=5` group, or a triple in a `<3` group.

### Inequality Respect

A kind of constraint respect which removes all candidates from an inequality group after placing an omino in one of its tiles.

### Omino Counting

Much as in sudoku, when a tile's candidates are reduced to one, we have effectively utilized one of a finite set of values and can often perform subsequent eliminations. Unlike sudoku, we can't place an omino until we know which domino to use and what orientation it should have. Still, an omino is effectively reserved.

Consider the below groups. The `<2` group can be occupied by a naught or a single, but we know it must be the naught because the only single is reserved by the `=1`.

```
##::#=1
::  ::
##::#<2

Dominoes:
21 03
```

#### Multireservations

If N tiles share the same N candidates between them, those candidates are all reserved. For example, in the puzzle below, We know that the naught and single must both go to the `<2`. We don't know which is where (until domino reduction is performed, discussed later) but we know that one must go in one of these tiles and the other in the other tile, therefore the naught and single are both effectively reserved and the `<4` can only be occupied by the remaining triple.

```
##;;#<2:#<4
::  ::  ::
#=5:##::##

Dominoes:
15 04 33
```

The same concept exists in sudoku. This is also very similar to but distinct from Inequality Reduction, which accomplishes the same result within an inequality constraint regardless of the available ominoes.

### Equality Counting 

When a group of tiles must be equal, we can determine which ominos could possibly work in that equality by checking the size of the group against how many of each omino we have. For example, if we know that an equality group has four tiles, and we only have three doubles (ominos of value 2), then none of the tiles in the group can have that value.

In the following puzzle, the equality group must have values of two in its tiles.

```
##::##
::  ::
##;;#==

Dominoes:
23 12
```

### Sum Bounding

Sometimes a group with a condition will become impossible to fill if one of its tiles is occupied by a value that is too small. For example, a two-tile group with the condition `12` must be filled by two sextets. If a pentet is used, the other omino must have value 7 or greater - which does not exist.

In the example below, the group of condition `11` must be spanned by the `56` domino since any other value in its tiles will make it impossible to fulfill.

```
##::##
::  ::
##;;#11
::  ::
##::#=3

Dominoes:
43 56 44
```

The value is trivially generalizable to greater-than constraints as well.

### Inequality Reduction

The same as doubles and triples and so on in Sudoku. If some set of tiles share the same number of unique candidates between them, then those candidates must appear in those tiles and not in others within the inequality.

For example, in the below puzzle, Sum Bounding demands that the `<3` group be occupied by singles (normally a double and naught would also work, but we don't have any naughts). Domino reduction (discussed later) reduces the candidates in the upper two tiles of the inequality to just 4 and 2, but we don't know which goes where (as it happens, both are valid solutions in this case).

```
    ##::#<3
    ;;  ;;
    ##::##
    ''
##::#!=
::  ::
##::#=3

Dominoes:
14 12 26 34
```

We therefore know that one of the values must be a quadruple and the other must be a double, so the bottom value must not be either - we remove those candidates. The triple and singles being reserved, the candidates for the lowest inequality tile have been reduced to only the sextet.

```
    ##::#<3
    ;;  ;;
    ##::##
    ''
2#--6!=
::  ::
##::#=3

Dominoes:
14 12 34
```

From here, the remainder othe solution is trivial.