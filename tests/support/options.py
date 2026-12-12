from mc_designsystem.components import DSOption

A, B, C, D = (DSOption(k, k.upper(), enabled=k != "d") for k in "abcd")
