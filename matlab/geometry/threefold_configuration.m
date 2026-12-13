
% Threefold planar configuration: unit vectors separated by 120 degrees.
angles = [0, 2*pi/3, 4*pi/3];
U = [cos(angles); sin(angles)];

disp("Vector sum (expected [0; 0]):");
disp(sum(U, 2));

figure;
quiver(zeros(1,3), zeros(1,3), U(1,:), U(2,:), 0, "LineWidth", 1.8);
axis equal;
grid on;
xlabel("x"); ylabel("y");
title("Threefold planar configuration");
legend("u_1", "u_2", "u_3", "Location", "best");
