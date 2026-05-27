`timescale 1ns / 1ps

module top(
    input signed [7:0] p0, p1, p2,
    input signed [7:0] p3, p4, p5,
    input signed [7:0] p6, p7, p8,
    output signed [15:0] final_out,
    output signed [15:0] conv_debug
);

wire signed [15:0] conv_out;

// Convolution
conv3x3 u1(
    p0,p1,p2,p3,p4,p5,p6,p7,p8,
    conv_out
);

// ReLU
relu u2(
    conv_out,
    final_out
);

// Debug signal
assign conv_debug = conv_out;

endmodule