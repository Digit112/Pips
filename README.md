# Pips

Pips is a great game served by the NY Times, in which you are presented with a map of tiles on which you can place dominoes. Various regions of the grid are blocked off with a constraint on the pips which can appear there.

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

Here, the tiles are denoted by `##` and the connections between them by `::`. To denote a blockout, we replace the colons with `--` or `||` (to show a domino must span these two tiles) or with blank spaces (to show a domino must *not*n span these two tiles.)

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

## Tile Candidacy Reduction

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

The symbols for a connection between tiles are modified if those tiles are in the same group.

- `||` becomes `\\`
- `  ` becomes `''`
- `-` and `--` become `~` and `~~`
- `:` and `::` become `;` and `;;`

Here's the same map as above but with the two `=1` groups are merged into a single group:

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
\\
#=1
```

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
||      ''      \\      ''      ||
5#      610     1#      517     3#
''      ||      ''      \\      ''
510     0=0     1#      5#      2=5
||      ''      ||      ''      ||
2#      0#~~0#  2#      3#--6#''612
```

And here are the same things, as they appear on the NYT website:

![image](images/blank.png)
![image](images/solved.png)


### Equality Counting 

When a group of tiles must be equal, we can determine which ominos could possibly work in that equality by checking the size of the group against how many of each omino we have.

