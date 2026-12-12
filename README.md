# KAYDiL README and Reference Manual

## List of operations in KAYDiL

### Arithmetic operations

  - "+" for addition, e.g. x = 2 2 +
  - "-" for subtraction, e.g. x = 4 2 -
  - "*" for multiplication, e.g. x = 2 2 *
  - "/" for division, e.g. x = 4 2 /
  - "%" for modulo, e.g. x = 5 3 %

### Comparative operations

  - ">=" for greater than or equal, e.g. x 100 >=
  - "!=" for not equal to, e.g. x 100 !=
  - "==" for is equal to , e.g. x 100 ==
  - ">" for greater than, e.g. x 100 >
  - "<" for less than, e.g. x 100 <
  - "<=" for less than or equal to, e.g. x 100 <=

### Trigonometric operations 
  - "sin" to find sine, e.g. x = 30 0 sin
  - "cos" to find cosine, e.g. x = 30 0 cos
  - "tan" to find tangent, e.g. x = 30 0 tan
  - "acos" to find arc / inverse of cos, e.g. y = x 0 acos
  - "asin" to find arc / inverse of sin, e.g. y = x 0 asin
  - "atan" to find arc / inverse of tan, e.g. y = x 0 atan

### Powers,exponents,roots and truncation
  - "cbrt" to find cube root, e.g. x = 27 0 cbrt
  - "sqrt" to find square root, e.g. x = 4 0 sqrt
  - "exp" to find e to the power of nomin, e.g. x = 2 0 exp
  - "power" to find nomin to the power off accus, e.g. x = 2 5 power
  - "trunc" to truncate, e.g. x = y 0 trunc

### Text output 

  - "yolla" to convert from ascii to char and display text, use cases and examples listed below in its
     own section.

## Basic description of KAYDiL

KAYDiL is a very simplistic stack based programming language made for fun using reverse polish 
notation equations, an equation in KAYDiL ALWAYS has 2 integers (no real values),the integer on 
the left is regarded to as the nomin and the integer on the right is the accus.

    > x = 2 2 +

## Guide for operations syntax 

In trigonometric operations,roots and truncations the nomin value is used
In the power operation the nomin is the the power of accus 
In arithmetic operations the nomin is acted upon by the accus 
In comparative operations the nomin is compared to the accus 

Generally, unless the equation only uses the nomin, the accus acts upon the nomin.
If only the nomin is used the accus should be left as 0, this is very inefficient and will be improved later.

# Text output 

For text outputs the "yolla" operation is used which takes in an ascii nomin and converts it to a char 
, this can be done through two methods decided through the value of the accus integer:

  1 - If the accus is not equal to zero, the values of nomin and accus are set into chars using ASCII 
  and the accus is concatenated to the nomin.

    > AA = 65 65 yolla

  2 - If the accus is equal to zero, the nomin integer is taken as a word with letters split up by zeros
  ,each zero is removed the remaining values are converted to ASCII and concatenated from left to right.

    > HELLO 72069076076079079 0 yolla

  NB: This method has a bug where the final character may be needed to repeated twice as seen above, this 
  will be fixed ASAP

# Iteration in KAYDiL

KAYDiL currently only uses a while loop, this can be repurposed into a for loop or an if statement, 
this is inefficient and will be improved later. The while loop works by searching for the nearest "end"
, thus nested while loops do not work in KAYDiL, this will be improved later. 

    > while x 100 <
      > x = x 2 *
    > end 

