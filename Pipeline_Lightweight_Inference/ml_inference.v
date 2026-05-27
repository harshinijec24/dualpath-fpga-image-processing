module ml_inference(
    input  [7:0] pixel,
    input  [7:0] prev_pixel,
    output reg decision
);

    reg [7:0] diff;

    always @(*) begin
        if (pixel > prev_pixel)
            diff = pixel - prev_pixel;
        else
            diff = prev_pixel - pixel;

        if (pixel + diff > 8'd120)
            decision = 1;
        else
            decision = 0;
    end

endmodule