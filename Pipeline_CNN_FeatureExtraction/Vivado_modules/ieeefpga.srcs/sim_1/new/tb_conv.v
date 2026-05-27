`timescale 1ns/1ps

module tb_conv;

// =========================
// INPUT PIXELS
// =========================
reg signed [7:0] p0,p1,p2,p3,p4,p5,p6,p7,p8;

// =========================
// OUTPUTS
// =========================
wire signed [15:0] final_out;
wire signed [15:0] conv_debug;

// =========================
// IMAGE MEMORY (16x16)
// =========================
reg [7:0] image [0:255];

// =========================
// VARIABLES
// =========================
integer i, j;
integer file;

// =========================
// DUT
// =========================
top uut(
    p0,p1,p2,p3,p4,p5,p6,p7,p8,
    final_out,
    conv_debug
);

// =========================
// MAIN PROCESS
// =========================
initial begin

    // Load image
    $readmemh("image.mem", image);

    // Open output file
    file = $fopen("output.txt", "w");

    // Sliding window
    for (i = 0; i < 14; i = i + 1) begin
        for (j = 0; j < 14; j = j + 1) begin

            p0 = image[i*16 + j];
            p1 = image[i*16 + j + 1];
            p2 = image[i*16 + j + 2];

            p3 = image[(i+1)*16 + j];
            p4 = image[(i+1)*16 + j + 1];
            p5 = image[(i+1)*16 + j + 2];

            p6 = image[(i+2)*16 + j];
            p7 = image[(i+2)*16 + j + 1];
            p8 = image[(i+2)*16 + j + 2];

            #10;

            // Save output
            $fwrite(file, "%d\n", final_out);

            // Debug print (VERY USEFUL)
            $display("(%0d,%0d) Conv=%0d Output=%0d", i, j, conv_debug, final_out);

        end
    end

    $fclose(file);
    $finish;

end

endmodule