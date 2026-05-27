module top;

   
    parameter SIZE = 1516892; 

    reg clk;

    reg [7:0] image [0:SIZE-1];
    reg [7:0] output_img [0:SIZE-1];

    reg [7:0] pixel;
    reg [7:0] prev_pixel;

    integer i;
    integer file;

    wire decision;

    ml_inference ml(
        .pixel(pixel),
        .prev_pixel(prev_pixel),
        .decision(decision)
    );


    initial clk = 0;
    always #5 clk = ~clk;


    initial begin
        i = 0;
        pixel = 0;
        prev_pixel = 0;

        $readmemh("image.mem", image);

        file = $fopen("output.mem", "w");

        if (file == 0) begin
            $display("ERROR opening file!");
            $finish;
        end
    end


    always @(posedge clk) begin
        if (i < SIZE) begin

            pixel <= image[i];
            output_img[i] <= image[i];
            $display("i=%d pixel=%d", i, image[i]);

            prev_pixel <= pixel;

            $fwrite(file, "%d\n", image[i]);

            i <= i + 1;

        end else begin
            $display("DONE");

            $fflush(file);
            $fclose(file);

            #20;
            $finish;
        end
    end

endmodule