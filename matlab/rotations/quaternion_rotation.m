
% Quaternion rotation demonstration, scalar-first convention [w x y z].
axisVector = [0; 0; 1];
axisVector = axisVector / norm(axisVector);
theta = pi/2;

q = [cos(theta/2), (axisVector*sin(theta/2)).'];
qConj = [q(1), -q(2:4)];

v = [1, 0, 0];
vPure = [0, v];

% Local Hamilton product function is defined at the end of this script.
rotatedPure = hamilton_product(hamilton_product(q, vPure), qConj);
disp("Rotated vector (expected approximately [0 1 0]):");
disp(rotatedPure(2:4));

function q = hamilton_product(a, b)
    w1=a(1); x1=a(2); y1=a(3); z1=a(4);
    w2=b(1); x2=b(2); y2=b(3); z2=b(4);
    q = [w1*w2-x1*x2-y1*y2-z1*z2, ...
         w1*x2+x1*w2+y1*z2-z1*y2, ...
         w1*y2-x1*z2+y1*w2+z1*x2, ...
         w1*z2+x1*y2-y1*x2+z1*w2];
end
