` timescale 1ns/1ps

module tb_image;
reg signed [7:0] p0,p1,p2,p3,p4,p5,p6,p7,p8;
wire signed [15:0] final_out;
wire signed [15:0] conv_debug;

reg [7:0] image [0:255];
integer i, j;
integer file;

top uut(
    p0,p1,p2,p3,p4,p5,p6,p7,p8,
    final_out,
    conv_debug
);


function [7:0] get_pixel;
    input integer x, y;
    begin
        if (x < 0 || x > 15 || y < 0 || y > 15)
            get_pixel = 0;
        else
            get_pixel = image[x*16 + y];
    end
endfunction

initial begin

    #50;

    $readmemh("image.mem", image);

    file = $fopen("output.txt", "w");

    if (file == 0) begin
        $display("ERROR opening file");
        $finish;
    end

    
    for (i = 0; i < 16; i = i + 1) begin
        for (j = 0; j < 16; j = j + 1) begin

            p0 = get_pixel(i-1, j-1);
            p1 = get_pixel(i-1, j);
            p2 = get_pixel(i-1, j+1);

            p3 = get_pixel(i, j-1);
            p4 = get_pixel(i, j);
            p5 = get_pixel(i, j+1);

            p6 = get_pixel(i+1, j-1);
            p7 = get_pixel(i+1, j);
            p8 = get_pixel(i+1, j+1);

            #20;

            $fdisplay(file, "%d", final_out);

            $display("(%0d,%0d) Conv=%0d Output=%0d", i, j, conv_debug, final_out);

        end
    end

    $fclose(file);
    $finish;

end

endmodule