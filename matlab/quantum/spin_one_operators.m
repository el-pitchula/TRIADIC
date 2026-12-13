
% Dimensionless spin-1 operators in basis |+1>, |0>, |-1>.
Sx = (1/sqrt(2)) * [0 1 0; 1 0 1; 0 1 0];
Sy = (1/sqrt(2)) * [0 -1i 0; 1i 0 -1i; 0 1i 0];
Sz = diag([1 0 -1]);

disp("Eigenvalues of Sz:");
disp(eig(Sz));

disp("Commutator [Sx,Sy] - i*Sz (expected zero):");
disp(Sx*Sy - Sy*Sx - 1i*Sz);

S2 = Sx*Sx + Sy*Sy + Sz*Sz;
disp("S^2 (expected 2*eye(3)):");
disp(S2);
