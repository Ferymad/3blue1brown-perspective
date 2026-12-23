Sixty seconds is enough to feel why, but not enough to also make it fully rigorous. The short version is a picture on the unit circle.

Put a point at angle θ on the unit circle: P = (cos θ, sin θ). Its height is sin θ, so how fast sin θ changes as θ grows is just how fast P climbs.

Now nudge θ forward by a tiny dθ. Because θ is in radians, dθ is the arc length P travels along the circle. P moves along the tangent, perpendicular to the radius, in the counterclockwise direction, so its unit tangent vector is (−sin θ, cos θ). In that tiny step, P climbs by cos θ · dθ. That is,

d(sin θ) = cos θ dθ, so (sin θ)′ = cos θ.

The vertical speed is cos θ — which is just the point's horizontal coordinate. You can feel the signs: at θ = 0 the sine curve is rising at its steepest, slope 1 = cos 0. At θ = π/2 it tops out, slope 0 = cos(π/2). At θ = π it plunges downward through zero, slope −1 = cos π.

What I'm skipping is the bookkeeping that turns "tiny dθ" into an actual limit; that is the rigorous part. And degrees would tack on a factor of π/180, because only radians measure arc length on the unit circle.
