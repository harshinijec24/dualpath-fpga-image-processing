`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 03/28/2026 08:58:15 AM
// Design Name: 
// Module Name: conv3x3
// Project Name: 
// Target Devices: 
// Tool Versions: 
// Description: 
// 
// Dependencies: 
// 
// Revision:
// Revision 0.01 - File Created
// Additional Comments:
// 
//////////////////////////////////////////////////////////////////////////////////

module conv3x3(
    input signed [7:0] p0, p1, p2,
    input signed [7:0] p3, p4, p5,
    input signed [7:0] p6, p7, p8,
    output signed [15:0] out
);

`include "kernel.vh"

assign out =
    p0*k0 + p1*k1 + p2*k2 +
    p3*k3 + p4*k4 + p5*k5 +
    p6*k6 + p7*k7 + p8*k8;

endmodule
