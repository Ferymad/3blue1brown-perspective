Honest answer: no — 60 seconds isn't enough for a complete proof from the limit definition. That takes radians, the limit $\sin h/h \to 1$, and the angle-addition formula. But it is enough to feel the reason.

Picture a point moving counterclockwise around the unit circle at angle $\theta$. Its coordinates are $(\cos\theta,\sin\theta)$, so its height is $\sin\theta$. Let $\theta$ increase at one radian per second. Radians measure arc length on a unit circle, so the point travels along the circle at speed $1$.

Its velocity points along the tangent, which is perpendicular to the radius. The radius points in direction $(\cos\theta,\sin\theta)$. Rotate that direction $90^\circ$ counterclockwise and you get the tangent direction:

$$(-\sin\theta,\;\cos\theta).$$

Since the speed is $1$, that is the actual velocity vector. Now read only its vertical component: $\cos\theta$. That vertical component is exactly how fast the point's height — $\sin\theta$ — is changing. Hence

$$\frac{d}{d\theta}\sin\theta=\cos\theta.$$

You can feel it at the landmarks. At $\theta=0$, the point is moving straight up at full speed, so its height is growing at rate $1=\cos 0$. At the top, $\theta=\pi/2$, it is moving horizontally, so its height is momentarily not changing: rate $0=\cos(\pi/2)$. Past the top, the tangent tilts downward and the height falls, matching cosine going negative.

One honesty note: this uses radians. In degrees the rate is $(\pi/180)\cos\theta$, because a degree is a smaller step around the circle.
